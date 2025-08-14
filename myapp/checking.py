from django.http import JsonResponse


def addanswer(request):
    print(request.POST)

    # Decode image from base64
    base64_str = request.POST['photo']
    image_data = base64.b64decode(base64_str)
    mdata=[]

    # Save decoded image to disk
    # image_path = r"C:\Users\USER\PycharmProjects\personalityprediction\media\headpose.jpg"


    # Optional: Also load as PIL image if needed for other functions
    image = Image.open(BytesIO(image_data))
    # image.save(r"C:\Users\USER\PycharmProjects\personalityprediction\media\headpose.jpg")
    image_path = r"C:\Users\USER\PycharmProjects\personalityprediction\output_image.jpg"

    image.save("output_image.jpg")  # Backup or use in local processing

    # Run custom camera-based check (if needed)
    r = camclick("output_image.jpg")

    # Run object detection
    res = objdet("output_image.jpg")
    print("==============================")
    print("Object Detection Results:", res)
    print("==============================")

    # Check for multiple persons or disallowed objects
    counter = Counter(res)
    pc = counter.get('person', 0)
    print("res",res)
    if pc > 1:
        return JsonResponse({"status": "na", "data": "Multi person detected"})

    if 'laptop' in res or 'cell phone' in res:
        return JsonResponse({"status": "na", "data": "Objects detected"})

    print("+++ Head pose verification starting +++")



    # Run headpose detection script with subprocess using Python 3.10
    hp = subprocess.run([
        r'C:\Users\USER\AppData\Local\Programs\Python\Python310\python.exe',
        r'C:\Users\USER\PycharmProjects\personalityprediction\headpose.py'
    ],input=image_path.encode('utf-8')

    )
    print("aaaaaaaaaaaaaaaaaaaa")

    with open(r'C:\Users\USER\PycharmProjects\personalityprediction\sample.txt', 'r') as file:
        content = file.read()
        print(content)
    print("completed")


    # head_pose_result = hp.stdout.strip()
    print("Head Pose:", content)

    # if content != "Facing Forward":
    #     return JsonResponse({"status": "na", "data": f"Invalid head direction: {head_pose_result}"})

    # === Answer Checking and Scoring ===
    qid = request.POST['qid']
    lid = request.POST['lid']
    sid = request.POST['sid']
    answer = request.POST['answer']
    canswer = request.POST['canswer']

    obq = question_table.objects.get(id=qid)

    # Vectorize answers and compute similarity
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([answer, canswer])
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    mark = obq.marks * similarity
    print("Cosine Similarity:", similarity)
    print("Score:", mark)
    if mark>1:
        if content!="Facing Forward":
            mark=mark-1
    # Save test result
    ob = test_result()
    ob.schedule_id = schedule_table.objects.get(id=sid)
    ob.question_id = obq
    ob.score = mark
    ob.total_mark = mark
    ob.status = 'completed'
    ob.result_date = datetime.datetime.today()
    ob.remarks = r
    ob.save()



    return JsonResponse({"status": "ok", "data": mdata})