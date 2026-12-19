# flacplayer

## Quickstart

```
cmake -H. -B_build_arm -DCMAKE_BUILD_TYPE=Release -DCMAKE_TOOLCHAIN_FILE=arm_toolchain.cmake
```

Copy [`asoundrc`](https://www.alsa-project.org/main/index.php/Asoundrc) into your home directory as `.asoundrc`
or as a system wide configuration `/etc/asound.conf`.

## Misc

http://www.volkerschatz.com/noise/alsa.html

```
cat /proc/asound/card1/pcm0p/sub0/status
cat /proc/asound/card1/pcm0p/sub0/sw_params
cat /proc/asound/card1/pcm0p/sub0/hw_params
```

https://www.kernel.org/doc/html/latest/sound/designs/timestamping.html

```
--------------------------------------------------------------> time
  ^               ^              ^                ^           ^
  |               |              |                |           |
 analog         link            dma              app       FullBuffer
 time           time           time              time        time
  |               |              |                |           |
  |< codec delay >|<--hw delay-->|<queued samples>|<---avail->|
  |<----------------- delay---------------------->|           |
                                 |<----ring buffer length---->|
```

ULN2 hardware parameters

```
ACCESS:  MMAP_INTERLEAVED RW_INTERLEAVED
FORMAT:  S24_3LE
SUBFORMAT:  STD MSBITS_MAX
SAMPLE_BITS: 24
FRAME_BITS: 96
CHANNELS: 4
RATE: [44100 192000]
PERIOD_TIME: [125 1000000]
PERIOD_SIZE: [6 192000]
PERIOD_BYTES: [72 2304000]
PERIODS: [2 1024]
BUFFER_TIME: (62 2000000]
BUFFER_SIZE: [12 384000]
BUFFER_BYTES: [144 4608000]
TICK_TIME: ALL
```

Note: can be printed by setting the output to `native` and log level to `verbose`.

Then period size * period is your total buffer size in bytes.
