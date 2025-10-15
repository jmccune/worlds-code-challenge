# Verification Counts of aggregation_verification_info.json
As verified on jsonpath.com

| JSONPATH                                    |      Counts      |            Notes |
|:--------------------------------------------|:----------------:|-----------------:|
| $.data.tracks.edges[*].node.id              |        79        |                  |
| $.data.tracks.edges[*].node.dataSource.type |        79        | all VIDEO_DEVICE |
| $.data.tracks.edges[*].node.tag             |      64 car      |                  |
| $.data.tracks.edges[*].node.tag             |    11 person     |                  |
| $.data.tracks.edges[*].node.tag             | 4 safety_barrier |                  |
| $.data.tracks.edges[*].node.detections      |   <see below>    |                  |

detections_per_track = [12,7,5,12,6,14,6,9,54,31,12,2,4,5,28,7,1,15,7,2,27,2,5,1,17,44,1,3,8,65,3,16,11,6,2,2,7,3,1,2,3,2,1,2,17,2,2,9,9,7,5,20,36,37,2,1,4,5,7,2,4,9,1,2,3,14,10,10,1,1,8,2,3,5,5,17,10,5,7]

total_tracks = 79
total_without_detections = 0
min_detections = 1
max_detections = 65
total_detections = 755
average = ~9.557


#verified with python...
```def run_it():
    sum = 0
    max = 0
    min = 0


    for num in detections_per_track:
        sum+= num
        if num > max:
            max = num
        if num < min:
            min = num


    print(sum)
    print(min)
    print(max)

if __name__ == "__main__":
    run_it()
 ```