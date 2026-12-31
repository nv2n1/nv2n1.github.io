---

title: "motion(1)"
name: "motion"
section: "1"
letter: "m"
url: "/docs/linux/man/1-motion/"
description: "motion – Detect motion using a video4linux device or network camera"
---

<p>motion – Detect motion using a video4linux device or network camera</p> <h2>SYNOPSIS</h2>
<pre><code>motion [ -hbnsm ] [ -c config file path ] [ -d level ] [ -k level ] [ -p pid_file ][ -l log_file ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Motion</i> uses a video4linux device or network camera to detect motion. If motion is detected both normal and motion pictures can be taken. Motion can also take actions to notify you if needed. Creation of automated snapshots is also possible.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Full path and filename of config file. For example: <i> /home/kurt/motion.conf </i> The default is <i> /usr/local/etc/motion</i> unless specified differently when building Motion. Many RPMs and Debian packages will use <i>/etc</i> or <i>/etc/motion</i> as the default.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help screen.</dd> 
<dt><b>-b</b></dt> 
<dd>Run in daemon mode.</dd> 
<dt><b>-n</b></dt> 
<dd>Run in non-daemon mode.</dd> 
<dt><b>-s</b></dt> 
<dd>Run in setup mode. Also forces non-daemon mode.</dd> 
<dt><b>-d</b></dt> 
<dd>Run with message log level 1-9.</dd> 
<dt><b>-k</b></dt> 
<dd>Run with message log type 1-9.</dd> 
<dt><b>-l</b></dt> 
<dd>Full path and file name for the log file.</dd> 
<dt><b>-p</b></dt> 
<dd>Full path and filename for process id file (pid file). E.g /var/run/motion.pid. Default is not defined. Pid file is only created when Motion is started in daemon mode.</dd> 
<dt><b>-m</b></dt> 
<dd>Start in pause mode.</dd>
</dl> <h2>CONFIG FILE OPTIONS</h2>
<p>These are the options that can be used in the config file. <i>They are overridden by the commandline!</i> All number values are integer numbers (no decimals allowed). Boolean options can be on or off (values &quot;1&quot;, &quot;yes&quot; and &quot;on&quot; all means true and any other value means false).</p>

<dl> 
<dt><b>daemon</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When specified as ON, Motion goes into daemon (background process) mode and releases the terminal.</p> 
<dl> 
<dt><b>setup_mode</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Start in Setup-Mode, daemon disabled.</p> 
<dl> 
<dt><b>pid_file</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>File to store the process ID, also called pid file.</p> 
<dl> 
<dt><b>log_file</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>File to save logs messages, if not defined stderr and syslog is used.</p> 
<dl> 
<dt><b>log_level</b></dt> 

</dl> <pre>Values: 1 to 9 (EMG, ALR, CRT, ERR, WRN, NTC, INF, DBG, ALL)
Default: 6 / NTC
Description:</pre>
<p>Specify the level of verbosity in the messages sent to the log.</p> 
<dl> 
<dt><b>log_type</b></dt> 

</dl> <pre>Values: COR, STR, ENC, NET, DBL, EVT, TRK, VID, ALL
Default: ALL
Description:</pre>
<p>Filter to log messages by type</p> 
<dl> 
<dt><b>quiet</b></dt> 

</dl> <pre>Values: on/off
Default: on
Description:</pre>
<p>Do not sound beeps when detecting motion</p> 
<dl> 
<dt><b>native_language</b></dt> 

</dl> <pre>Values: boolean
Default: on
Description:</pre>
<p>Use this option to enable native language on the webcontrol and log message. Specify off to have messages provided in English.</p> 
<dl> 
<dt><b>camera_name</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>User specified string to describe the camera.</p> 
<dl> 
<dt><b>camera_id</b></dt> 

</dl> <pre>Values: Numeric identification number for the camera
Default: The order in which the camera is opened by Motion
Description:</pre>
<p>Use this option to assign a number to each camera that is consistent every time that Motion is started. By default Motion will assign a number based upon the sequence in which it reads the configuration and this sequence may not be the same every time that Motion starts.</p> 
<dl> 
<dt><b>camera</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>This option specifies the full path and file name to individual camera files. This option can be listed multiple times. Each camera file should contain the options that are unique to that camera/video device. Common options are obtained from the motion.conf file and values are overwritten from each camera file. While the motion.conf includes four sample camera files, the actual limit of cameras is only dependent upon the machine capabilities. Remember: If you have more than one camera you must have one camera file for each one. For example, 2 cameras would require 3 files: The motion.conf file AND camera1.conf and camera2.conf. only put the options that are unique to each camera in the camera config files.</p> 
<dl> 
<dt><b>camera_dir</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>This option specifies the optional subdirectory that contains the camera config files.</p> 
<dl> 
<dt><b>target_dir</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>Target base directory for pictures and films. It is recommended to use an absolute path. If this option is not defined, the current working directory is used. This option accepts the conversion specifiers included at the end of this manual.</p> 
<dl> 
<dt><b>video_device</b></dt> 

</dl> <pre>Values: User specified string
Default: /dev/video0
Description:</pre>
<p>String to specify the video device to be used for capturing. The format is usually /dev/videoX where X varies depending upon the video devices connected to the computer. For FreeBSD certain devices use the bktr subsystem and they will use /dev/bktr0.</p> 
<dl> 
<dt><b>video_params</b></dt> 

</dl> <pre>Values: User specified string
Default: None
Description:</pre>
<p>String to specify the parameters to pass in for a video_device. The parameters permitted are dependent upon the device. This only applies to V4L2 devices. The Motion log reports all the available options for the device.</p> 
<dl> 
<dt><b>auto_brightness</b></dt> 

</dl> <pre>Values: 0 - 3
Default: 0
Description:</pre>
<p>The auto_brightness feature uses the device options to adjust the brightness Only recommended for cameras without auto brightness. 0-disabled, 1=Use brightness, 2=Use exposure, 3=Use absolute exposure.</p> 
<dl> 
<dt><b>tuner_device</b></dt> 

</dl> <pre>Values: User Specified String
Default: /dev/tuner0
Description:</pre>
<p>Tuner device to be used for capturing images. This is ONLY used for FreeBSD.</p> 
<dl> 
<dt><b>roundrobin_frames</b></dt> 

</dl> <pre>Values: 1 to unlimited
Default: 1
Description:</pre>
<p>Number of frames to capture in each roundrobin step</p> 
<dl> 
<dt><b>roundrobin_skip</b></dt> 

</dl> <pre>Values: 1 to unlimited
Default: 1
Description:</pre>
<p>Number of frames to skip before each roundrobin step</p> 
<dl> 
<dt><b>roundrobin_switchfilter</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Filter out noise generated by roundrobin</p> 
<dl> 
<dt><b>netcam_url</b></dt> 

</dl> <pre>Values: User specified string
Default: None
Description:</pre>
<p>Full connection URL string to use to connect to a network camera. In addition to standard camera protocols, the following prefixes are added by the Motion application.</p>
<p>ftp:// mjpg:// mjpeg:// file:// v4l2://</p>
<p>The connection string is camera specific. It is usually the same as what other video playing applications would use to connect to the camera stream.</p> 
<dl> 
<dt><b>netcam_params</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>User specified parameters for the network camera.</p> 
<dl> 
<dt><b>netcam_high_url</b></dt> 

</dl> <pre>Values: User specified string
Default: None
Description:</pre>
<p>Full connection URL string to use to connect to a high resolution network camera. The URL must provide a stream of images instead of only a static image. The following prefixes are recognized</p>
<p>rtsp:// rtmp://</p>
<p>The connection string is camera specific. It is usually the same as what other video playing applications would use to connect to the camera stream. Motion currently only supports basic authentication for the cameras. Digest is not currently supported. Basic authentication can be specified in the URL or via the netcam_userpass option.</p> 
<dl> 
<dt><b>netcam_high_params</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>User specified parameters for the network camera.</p> 

<dl> 
<dt><b>netcam_userpass</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>The user id and password required to access the network camera string. Only basic authentication is supported at this time. Format is in user:password format when both a user name and password are required.</p> 
<dl> 
<dt><b>width</b></dt> 

</dl> <pre>Values: Dependent upon video device
Default: 640
Description:</pre>
<p>Image width in pixels for the video device.</p> 
<dl> 
<dt><b>height</b></dt> 

</dl> <pre>Values: Dependent upon video device
Default: 480
Description:</pre>
<p>Image height in pixels for the video device</p> 
<dl> 
<dt><b>framerate</b></dt> 

</dl> <pre>Values: 2 - 100
Default: 15
Description:</pre>
<p>The maximum number of frames to capture in 1 second. The default of 100 will normally be limited by the capabilities of the video device. Typical video devices have a maximum rate of 30.</p> 
<dl> 
<dt><b>minimum_frame_time</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 0
Description:</pre>
<p>The minimum time in seconds between capturing picture frames from the camera. The default of 0 disables this option and relies upon the capture rate of the camera. This option is used when you want to capture images at a rate lower than 2 per second.</p> 
<dl> 
<dt><b>rotate</b></dt> 

</dl> <pre>Values: 0, 90, 180, 270
Default: 0
Description:</pre>
<p>Rotate image this number of degrees. The rotation affects all saved images as well as movies.</p> 
<dl> 
<dt><b>flip_axis</b></dt> 

</dl> <pre>Values: none, v, h
Default: none
Description:</pre>
<p>Flip the images vertically or horizontally. The flip affects all saved images as well as movies.</p> 
<dl> 
<dt><b>locate_motion_mode</b></dt> 

</dl> <pre>Values: on/off/preview
Default: off
Description:</pre>
<p>When specified as 'on', locate and draw a box around the moving object. When set 'preview', only draw a box in preview_shot pictures.</p> 
<dl> 
<dt><b>locate_motion_style</b></dt> 

</dl> <pre>Values:</pre> <p>box : Draw traditional box around the part of the image generating the motion</p><p>redbox : Draw a red box around the part of the image generating the motion</p><p>cross : Draw a cross on the part of the image generating the motion</p><p>redcross : Draw a red cross on the part of the image generating the motion</p>
<pre>Default: box
Description:</pre>
<p>When locate_motion_mode is enable, this option specifies how the motion will be indicated on the image.</p> 
<dl> 
<dt><b>text_left</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>Text to place in lower left corner of image. Format specifiers follow C function <a href="/docs/linux/man/3-strftime/">strftime</a>(3)</p> 
<dl> 
<dt><b>text_right</b></dt> 

</dl> <pre>Values: User specified string
Default: %Y-%m-%d\n%T
Description:</pre>
<p>Text to place in lower right corner of image. Format specifiers follow C function <a href="/docs/linux/man/3-strftime/">strftime</a>(3)</p> 
<dl> 
<dt><b>text_changes</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When specified, draw the number of changed pixed on the images. This option will normally be set to off except when you setup and adjust the motion settings. The text is placed in upper right corner of the image.</p> 
<dl> 
<dt><b>text_scale</b></dt> 

</dl> <pre>Values: 1 to 10
Default: 1
Description:</pre>
<p>The scale at which to draw text over the image.</p> 
<dl> 
<dt><b>text_event</b></dt> 

</dl> <pre>Values: User specified string
Default: %Y%m%d%H%M%S
Description:</pre>
<p>Define the value of the special event conversion specifier %C. The user can use any conversion specifier in this option except %C. Date and time values are from the timestamp of the first image in the current event. The %C can be used filenames and text_left/right for creating a unique identifier for each event.</p> 
<dl> 
<dt><b>emulate_motion</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Always save images even if there was no motion.</p> 
<dl> 
<dt><b>pause</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When Motion is started, pause the motion detection.</p> 
<dl> 
<dt><b>threshold</b></dt> 

</dl> <pre>Values: 1 to unlimited
Default: 1500
Description:</pre>
<p>Threshold for number of changed pixels in an image that triggers motion detection</p> 
<dl> 
<dt><b>threshold_maximum</b></dt> 

</dl> <pre>Values: 0, 1 to unlimited
Default: 0
Description:</pre>
<p>Maximum of changed pixels in an image that triggers motion detection. A value of zero disables this option.</p> 
<dl> 
<dt><b>threshold_tune</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Automatically tune the threshold down if possible.</p> 
<dl> 
<dt><b>noise_level</b></dt> 

</dl> <pre>Values: 1 to unlimited
Default: 32
Description:</pre>
<p>Noise threshold for the motion detection.</p> 
<dl> 
<dt><b>noise_tune</b></dt> 

</dl> <pre>Values: on/off
Default: on
Description:</pre>
<p>Automatically tune the noise threshold</p> 
<dl> 
<dt><b>despeckle_filter</b></dt> 

</dl> <pre>Values:</pre> <pre>e/E : erode
d/D : dilate
l : label</pre> <pre>Default: Not defined
Description:</pre>
<p>Despeckle motion image using (e)rode or (d)ilate or (l)abel. The recommended value is EedDl. Any combination (and number of) of E, e, d, and D is valid. (l)abeling must only be used once and the 'l' must be the last letter. Comment out to disable</p> 

<dl> 
<dt><b>area_detect</b></dt> 

</dl> <pre>Values: 1 to 9
Default: Not Defined
Description:</pre>
<p>When motion is detected in the predefined areas indicated below, trigger the script indicated by the on_area_detected. The trigger is only activated once during an event. one or more areas can be specified with this option. Note that this option is only used to trigger the indicated script. It does not limit all motion detection events to only the area indicated.</p><p>Image Areas</p>
<p>123</p>
<p>456</p>
<p>789</p> 
<dl> 
<dt><b>mask_file</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>When particular area should be ignored for motion, it can be accomplished using a PGM mask file. The PGM mask file is a specially constructed mask file that allows the user to indicate the areas for which motion should be monitored. This option specifies the full path and name for the mask file.</p> 
<dl> 
<dt><b>mask_privacy</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The PGM mask file is a specially constructed mask file that allows the user to indicate the areas to remove from all images. This option specifies the full path and name for the privacy mask file.</p> 
<dl> 
<dt><b>smart_mask_speed</b></dt> 

</dl> <pre>Values: 0 to 10
Default: 0 (off)
Description:</pre>
<p>Speed of mask changes when creating a dynamic mask file.</p> 
<dl> 
<dt><b>lightswitch_percent</b></dt> 

</dl> <pre>Values: 0 to 100
Default: 0
Description:</pre>
<p>Ignore sudden massive light intensity changes. Triggers when the percentage of the picture area that changed intensity is greater than this value.</p> 
<dl> 
<dt><b>lightswitch_frames</b></dt> 

</dl> <pre>Values: 1 to 1000
Default: 5
Description:</pre>
<p>Number of frames to ignore when lightswitch has been triggered.</p> 
<dl> 
<dt><b>minimum_motion_frames</b></dt> 

</dl> <pre>Values: 1 to unlimited
Default: 1
Description:</pre>
<p>The minimum number of picture frames in a row that must contain motion before a event is triggered. The default of 1 means that all motion is detected. The recommended range is 1 to 5.</p> 
<dl> 
<dt><b>event_gap</b></dt> 

</dl> <pre>Values: -1 to unlimited
Default: 60
Description:</pre>
<p>The number of seconds of no motion that triggers the end of an event. An event is defined as a series of motion images taken within a short timeframe. The recommended value is 60 seconds. The value -1 is allowed and disables events causing all Motion to be written to one single movie file and no pre_capture. If set to 0, motion is running in gapless mode. Movies don't have gaps anymore. An event ends right after no more motion is detected and post_capture is over.</p> 
<dl> 
<dt><b>pre_capture</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 0
Description:</pre>
<p>The number of pre-captured (buffered) pictures from before motion was detected that will be output upon motion detection. The recommended range is 0 to 5. It is not recommended to use large values since it will cause Motion to skip frames. To smooth movies use larger values of post_capture instead.</p> 
<dl> 
<dt><b>post_capture</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 0
Description:</pre>
<p>Number of frames to capture after motion is no longer detected.</p> 
<dl> 
<dt><b>Script Options</b></dt> 

</dl> <pre>on_event_start, on_event_end, on_picture_save
on_motion_detected, on_area_detected, on_movie_start
on_movie_end, on_camera_lost, on_camera_found
</pre> <pre>Values: User defined string
Default: Not defined
Description:</pre>
<p>Specify the full path and file name for the script to execute when the indicated event occurs. When a file name is required for the script, append a %f to the script string.</p> 

<dl> 
<dt><b>picture_output</b></dt> 

</dl> <pre>Values: on, off, first, best, center
Default: off
Description:</pre>
<p>Output pictures when motion is detected. When set to 'first', only the first picture of an event is saved. Picture with most motion of an event is saved when set to 'best'. Picture with motion nearest center of picture is saved when set to 'center'. Can be used as preview shot for the corresponding movie.</p> 
<dl> 
<dt><b>picture_output_motion</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Output pictures with only the pixels moving object (ghost images)</p> 
<dl> 
<dt><b>picture_type</b></dt> 

</dl> <pre>Values: jpeg/ppm/webp/grey
Default: jpeg
Description:</pre>
<p>The file type of output images</p> 
<dl> 
<dt><b>picture_quality</b></dt> 

</dl> <pre>Values: 1 to 100
Default: 75
Description:</pre>
<p>The quality (in percent) to be used by the jpeg and webp compression</p> 
<dl> 
<dt><b>picture_exif</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>Text to include in a JPEG EXIF comment</p> 
<dl> 
<dt><b>picture_filename</b></dt> 

</dl> <pre>Values: User specified string
Default: %v-%Y%m%d%H%M%S-%q
Description:</pre>
<p>The file path for motion triggered images (jpeg, ppm or webp) relative to target_dir. The file extension .jpg, .ppm or .webp is automatically added so do not include this. Set to 'preview' together with best-preview feature enables special naming convention for preview shots. This option accepts the conversion specifiers included at the end of this manual.</p> 
<dl> 
<dt><b>snapshot_interval</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 0
Description:</pre>
<p>When specified as 0, the snapshot feature is disabled. When a value is specified, the value indicates the number of seconds between snapshots.</p> 
<dl> 
<dt><b>snapshot_filename</b></dt> 

</dl> <pre>Values: User specified string
Default: %v-%Y%m%d%H%M%S-snapshot
Description:</pre>
<p>The file path for snapshots relative to target_dir. The file extension .jpg, .ppm or .webp is automatically added so do not include this. A symbolic link called lastsnap.jpg created in the target_dir will always point to the latest snapshot, unless snapshot_filename is exactly 'lastsnap' This option accepts the conversion specifiers included at the end of this manual.</p> 
<dl> 
<dt><b>movie_output</b></dt> 

</dl> <pre>Values: on/off
Default: on
Description:</pre>
<p>Use ffmpeg to encode movies of the motion.</p> 
<dl> 
<dt><b>movie_output_motion</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Use ffmpeg to encode movies with only the pixels moving object (ghost images)</p> 
<dl> 
<dt><b>movie_max_time</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 120
Description:</pre>
<p>Maximum length in seconds of a movie. When value is exceeded a new movie file is created. The value of 0 means that there is no limit.</p> 
<dl> 
<dt><b>movie_bps</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 400000
Description:</pre>
<p>Bitrate to be used by the ffmpeg encoder. This option is ignored if movie_quality is not 0.</p> 
<dl> 
<dt><b>movie_quality</b></dt> 

</dl> <pre>Values: 0 to 100
Default: 60
Description:</pre>
<p>Enable and define the variable bitrate for the ffmpeg encoder. movie_bps is ignored if variable bitrate is enabled. When specified as 0, use the fixed bitrate defined by movie_bps. When defined as 1 - 100 varies the quality of the movie. A value of 1 is worst quality versus a value of 100 is best quality.</p> 
<dl> 
<dt><b>movie_codec</b></dt> 

</dl> <pre>Values:</pre> <pre>Motion videos:</pre> <pre>mpeg4 - Creates .avi file
msmpeg4 - Creates .avi file
swf - Flash film with extension .swf
flv - Flash video with extension .flv
ffv1 - FF video codec 1 for Lossless Encoding
mov - QuickTime
mp4 - MPEG-4 Part 14 H264 encoding
mkv - Matroska H264 encoding
hevc - H.265 / HEVC (High Efficiency Video Coding)</pre> <pre>Default: mkv
Description:</pre>
<p>For regular motion videos, the container/codec must be available in the ffmpeg installed on the computer.</p> 
<dl> 
<dt><b>movie_duplicate_frames</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When creating videos, should frames be duplicated in order to keep up with the requested frames per second</p> 
<dl> 
<dt><b>movie_passthrough</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When using a rtsp camera, make movies without decoding the stream.</p> 
<dl> 
<dt><b>movie_filename</b></dt> 

</dl> <pre>Values: User specified string
Default: %v-%Y%m%d%H%M%S
Description:</pre>
<p>File path for motion triggered ffmpeg films (movies) relative to target_dir. The extensions(.swf, .avi, etc) are automatically added so do not include them This option accepts the conversion specifiers included at the end of this manual.</p> 
<dl> 
<dt><b>movie_extpipe_use</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Use the external pipe in order to encode videos. This is a replacement option for the FFMPEG builtin encoder for movie_output only. The options movie_filename and timelapse_filename are also used from the ffmpeg feature</p> 
<dl> 
<dt><b>movie_extpipe</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>Command line string to receive and process a pipe of images to encode. Generally, use '-' for STDIN</p> 
<dl> 
<dt><b>timelapse_interval</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 0
Description:</pre>
<p>Number of seconds between frame captures for a timelapse movie. Specify 0 to disable the timelapse.</p> 
<dl> 
<dt><b>timelapse_mode</b></dt> 

</dl> <pre>Values:</pre> <pre>hourly
daily
weekly-sunday
weekly-monday
monthly
manual</pre> <pre>Default: daily
Description:</pre>
<p>File rollover mode for the timelapse video.</p> 
<dl> 
<dt><b>timelapse_fps</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 30
Description:</pre>
<p>Frames per second used for playback of the timelapse video.</p> 
<dl> 
<dt><b>timelapse_codec</b></dt> 

</dl> <pre>Values:</pre> <pre>mpg - Creates mpg file with mpeg-2 encoding.
mpeg4 - Creates avi file with the default encoding.</pre> <pre>Default: mpg
Description:</pre>
<p>For mpg timelapse videos, if motion is shutdown and restarted, new pics will be appended to any previously created file with name indicated for timelapse. For mpeg4 timelapse videos, if motion is shutdown and restarted, new pics will create a new file with the name indicated for timelapse.</p> 
<dl> 
<dt><b>timelapse_filename</b></dt> 

</dl> <pre>Values: User specified string
Default: %Y%m%d-timelapse
Description:</pre>
<p>File path for timelapse movies relative to target_dir. The file extensions(.mpg .avi) are automatically added so do not include them This option accepts the conversion specifiers included at the end of this manual.</p> 
<dl> 
<dt><b>video_pipe</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>Output images to a video4linux loopback device.</p> 
<dl> 
<dt><b>video_pipe_motion</b></dt> 

</dl> <pre>Values: User specified string
Default: Not Defined
Description:</pre>
<p>Output motion images to a video4linux loopback device.</p> 
<dl> 
<dt><b>webcontrol_port</b></dt> 

</dl> <pre>Values: 0 to maximum port number
Default: 0
Description:</pre>
<p>Port number for the web control / preview page.</p> 
<dl> 
<dt><b>webcontrol_ipv6</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Listen to IPv6 localhost instead of IPv4. This option is also applicable for all streams.</p> 
<dl> 
<dt><b>webcontrol_localhost</b></dt> 

</dl> <pre>Values: on/off
Default: on
Description:</pre>
<p>Restrict control connections to localhost only</p> 
<dl> 
<dt><b>webcontrol_parms</b></dt> 

</dl> <pre>Values:</pre> <pre>0 = No parameters available to change on web control
1 = Limited list of parameters available to change
2 = Advanced list of parameters (usually requires restart to become effective)
3 = Restricted list of parameters (User IDs, passwords, commands to execute, etc)</pre> <pre>Default: 0
Description:</pre>
<p>The type of parameters that are able to be modified via the web interface. This parameter can never be modified via the web interface and must be specified directly in the configuration file.</p> 
<dl> 
<dt><b>webcontrol_interface</b></dt> 

</dl> <pre>Values: 0-2
Default: 0
Description:</pre>
<p>Specified the web control interface type. 0=css, 1=text, 2=legacy</p> 
<dl> 
<dt><b>webcontrol_auth_method</b></dt> 

</dl> <pre>Values:</pre> <pre>0 = disabled
1 = Basic authentication
2 = MD5 digest (the safer authentication)</pre> <pre>Default: 0
Description:</pre>
<p>The authentication method to use for the webcontrol.</p> 
<dl> 
<dt><b>webcontrol_authentication</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The username and password to use for authentication of the webcontrol. The format is Username:Password</p> 
<dl> 
<dt><b>webcontrol_tls</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When specified as on, use SSL/TLS for the webcontrol.</p> 
<dl> 
<dt><b>webcontrol_cert</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The full path to the SSL certification file for webcontrol</p> 
<dl> 
<dt><b>webcontrol_key</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The full path to the SSL key file for webcontrol</p> 
<dl> 
<dt><b>webcontrol_header_params</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The comma separated header=value pairs to use for the webcontrol responses.</p> 
<dl> 
<dt><b>webcontrol_lock_attempts</b></dt> 

</dl> <pre>Values: integer
Default: 5
Description:</pre>
<p>The number of failed authentication attempts before IP is locked out.</p> 
<dl> 
<dt><b>webcontrol_lock_minutes</b></dt> 

</dl> <pre>Values: integer
Default: 5
Description:</pre>
<p>The number of minutes a failed authentication IP is locked out.</p> 
<dl> 
<dt><b>webcontrol_lock_max_ips</b></dt> 

</dl> <pre>Values: integer
Default: 5
Description:</pre>
<p>The maximum number of concurrent IPs that can be locked out.</p> 
<dl> 
<dt><b>stream_port</b></dt> 

</dl> <pre>Values: 0 to port number limit
Default: 0
Description:</pre>
<p>This option is the port number that the mini-http server listens on for streams of the pictures.</p> 
<dl> 
<dt><b>stream_localhost</b></dt> 

</dl> <pre>Values: on/off
Default: on
Description:</pre>
<p>Restrict stream connections to localhost only</p> 
<dl> 
<dt><b>stream_auth_method</b></dt> 

</dl> <pre>Values:</pre> <pre>0 = disabled
1 = Basic authentication
2 = MD5 digest (the safer authentication)</pre> <pre>Default: 0
Description:</pre>
<p>The authentication method to use for viewing the stream.</p> 
<dl> 
<dt><b>stream_authentication</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The username and password to use for authentication of the stream. The format is Username:Password</p> 
<dl> 
<dt><b>stream_tls</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When specified as on, use SSL/TLS for the stream port.</p> 
<dl> 
<dt><b>stream_header_params</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The comma separated header=value pairs to send for the stream responses.</p> 
<dl> 
<dt><b>stream_preview_scale</b></dt> 

</dl> <pre>Values: 1 to 100
Default: 25
Description:</pre>
<p>This defines what percentage the stream image should be scaled to for the preview page</p> 
<dl> 
<dt><b>stream_preview_newline</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>When the image is put on the preview page, should the image start on a new line. This option allows the user to specify whether the preview images should be side by side or stacked on the page.</p> 
<dl> 
<dt><b>stream_preview_method</b></dt> 

</dl> <pre>Values: 0 to 2
Default: 0
Description:</pre>
<p>Method to display images on webcontrol page. 0=Full, 1=Substream, 2=Static</p> 
<dl> 
<dt><b>stream_quality</b></dt> 

</dl> <pre>Values: 1 to 100
Default: 50
Description:</pre>
<p>The quality in percent for the jpg images streamed.</p> 
<dl> 
<dt><b>stream_grey</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Send the live stream of the camera in grey (black and white) instead of color.</p> 
<dl> 
<dt><b>stream_maxrate</b></dt> 

</dl> <pre>Values: 1 to unlimited
Default: 1
Description:</pre>
<p>Maximum frame rate to send to stream</p> 
<dl> 
<dt><b>stream_motion</b></dt> 

</dl> <pre>Values: on,off
Default: off
Description:</pre>
<p>Limit stream to 1 fps when no motion is being detected.</p> 
<dl> 
<dt><b>database_type</b></dt> 

</dl> <pre>Values: mysql, mariadb, postgresql, sqlite3
Default: Not defined
Description:</pre>
<p>The type of database being used.</p> 
<dl> 
<dt><b>database_dbname</b></dt> 

</dl> <pre>Values: User defined string
Default: Not defined
Description:</pre>
<p>The name of the database being used (dbname). For SQLite3, the full path to the database.</p> 
<dl> 
<dt><b>database_host</b></dt> 

</dl> <pre>Values: User defined string
Default: localhost
Description:</pre>
<p>The hostname, DNS name, or IP address at which the database is running. Optionally for PostgreSQL, full path of the local directory containing its Unix domain pipe. For SQLite3, ignored.</p> 
<dl> 
<dt><b>database_port</b></dt> 

</dl> <pre>Values: 0 to maximum port number
Default: Not defined
Description:</pre>
<p>TCP port number used for database access. For SQLite3, ignored. Default ports used by DBMSs: MySQL &amp; MariaDB, 3306; PostgreSQL, 5432.</p> 

<dl> 
<dt><b>database_user</b></dt> 

</dl> <pre>Values: User defined string
Default: Not Defined
Description:</pre>
<p>The username to access the database. For SQLite3, ignored.</p> 
<dl> 
<dt><b>database_password</b></dt> 

</dl> <pre>Values: User defined string
Default: Not Defined
Description:</pre>
<p>The database password for the user to access the database. For SQLite3, ignored.</p> 
<dl> 
<dt><b>database_busy_timeout</b></dt> 

</dl> <pre>Values: 0 to unlimited
Default: 0
Description:</pre>
<p>SQLite3 only: database wait time in milliseconds for locked database to be unlocked before returning database locked error</p> 
<dl> 
<dt><b>sql_log_picture</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Log to the database when creating motion triggered picture file</p> 
<dl> 
<dt><b>sql_log_snapshot</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Log to the database when creating a snapshot image file</p> 
<dl> 
<dt><b>sql_log_movie</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Log to the database when creating motion triggered movie file</p> 
<dl> 
<dt><b>sql_log_timelapse</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Log to the database when creating timelapse movies file</p> 
<dl> 
<dt><b>sql_query</b></dt> 

</dl> <pre>Values: User defined string
Default: Not defined
Description:</pre>
<p>SQL statement to execute when Motion saves an image file or begins recording a movie and the corresponding file type's sql_log_* configuration option is set on. Use same conversion specifiers as for text features. Additional special conversion specifiers are:</p><p>%n = the number representing the file_type %f = filename with full path</p><p>Sample table set up (not sql_query):</p><p>Mysql: CREATE TABLE security (camera INTEGER NOT NULL, filename CHAR(80) NOT NULL, frame INTEGER, file_type INTEGER NOT NULL, time_stamp DATETIME NOT NULL, text_event CHAR(255));</p>
<p>Postgresql: CREATE TABLE security (camera INTEGER NOT NULL, filename VARCHAR NOT NULL, frame INTEGER, file_type INTEGER NOT NULL, time_stamp TIMESTAMP NOT NULL, text_event VARCHAR);</p><p>Sample sql_query</p><p>INSERT INTO security(camera, filename, frame, file_type, time_stamp, text_event) VALUES(%t, '%f', %q, %n, '%Y-%m-%d %T', '%C')</p> 
<dl> 
<dt><b>sql_query_start</b></dt> 

</dl> <pre>Values: User defined string
Default: Not defined
Description:</pre>
<p>SQL statement to execute at the start of a motion event. When the related table schema (and, for PostgreSQL, a RETURNING clause included in this statement) provide for it, the database generates a table-unique event ID that is returned and substituted for the %{dbeventid} conversion specifier. When no valid value is returned, %{dbeventid} is replaced by zero.</p> 
<dl> 
<dt><b>sql_query_stop</b></dt> 

</dl> <pre>Values: User defined string
Default: Not defined
Description:</pre>
<p>SQL statement to execute upon closure of a motion event movie or timelapse movie file, provided the corresponding file type's sql_log_* configuration option is set on.</p> 
<dl> 
<dt><b>track_type</b></dt> 

</dl> <pre>Values:</pre> <pre>0 = none
1 = stepper
2 = iomojo
3 = pwc
4 = generic
5 = uvcvideo
6 = servo</pre> <pre>Default: 0
Description:</pre>
<p>This option specifies the type of tracker. The generic type enables the definition of motion center and motion size to be used with the conversion specifiers for options like on_motion_detected</p> 
<dl> 
<dt><b>track_auto</b></dt> 

</dl> <pre>Values: on/off
Default: off
Description:</pre>
<p>Enables/disables the automatic tracking.</p> 
<dl> 
<dt><b>track_port</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>The serial port of the motor. For example /dev/ttyS0</p> 
<dl> 
<dt><b>Tracking options</b></dt> 

</dl> <pre>track_motorx, track_motorx_reverse, track_motory, track_motory_reverse
track_maxx, track_minx, track_maxy, track_miny, track_homex, track_homey
track_iomojo_id, track_step_angle_x, track_step_angle_y, track_move_wait
track_speed, track_stepsize
</pre> <pre>Values: device dependent
Default: 0
Description:</pre>
<p>These options specify the parameters for cameras with tracking capabilities.</p> 
<dl> 
<dt><b>track_generic_move</b></dt> 

</dl> <pre>Values: User specified string
Default: Not defined
Description:</pre>
<p>Full path and file name for the script to execute to move a camera in generic tracking mode.</p> 

 <h2>SIGNALS</h2>
<p>Motion responds to the following signals:</p>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>The config file will be reread.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>If needed motion will create an movie file of the last event and exit</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Motion will create an movie file of the current event.</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt><b>Snapshot</b></dt> 
<dd>A snapshot is a picture taken at regular intervals independently of any movement in the picture.</dd> 
<dt><b>Motion image</b></dt> 
<dd>A &quot;motion&quot; image/movie shows the pixels that have actually changed during the last frames. These pictures are not very useful for normal presentation to the public but they are quite useful for testing and tuning and making mask files as you can see exactly where motion sees something moving. Motion is shown in greytones. If labelling is enabled the largest area is marked as blue. Smart mask is shown in read.</dd> 
<dt><b>Normal image</b></dt> 
<dd>A &quot;normal&quot; image is the real image taken by the camera with text overlayed.</dd> 
<dt><b>Cameras and config files</b></dt> 
<dd>If Motion was invoked with command line option -c pathname Motion will expect the config file to be as specified. When you specify the config file on the command line with -c you can call it anything. <br/> If you do not specify -c or the filename you give Motion does not exist, Motion will search for the configuration file called 'motion.conf' in the following order: <br/> 1. Current directory from where motion was invoked <br/> 2. Then in a directory called '.motion' in the current users home directory (shell environment variable $HOME). E.g. /home/goofy/.motion/motion.conf <br/> 3. The motion/ subdirectory inside the directory defined by the --sysconfdir=DIR when running .configure during installation of Motion (If this option was not defined the default is /usr/local/etc/) <br/> If you have write access to /usr/local/etc/motion then the editor recommends having only one motion.conf file in the default /usr/local/etc/motion directory. <br/> Motion has a configuration file in the distribution package called motion-dist.conf. When you run 'make install' this files gets copied to the /usr/local/etc/motion directory. <br/> The configuration file needs to be renamed from motion-dist.conf to motion.conf. The original file is called motion-dist.conf so that your perfectly working motion.conf file does not accidentally get overwritten when you re-install or upgrade to a newer version of Motion. <br/> If you have more than one camera you should not try and invoke Motion more times. Motion is made to work with more than one camera in a very elegant way and the way to do it is to create a number of camera config files. Motion will then create an extra thread of itself for each camera. If you only have one camera you only need the motion.conf file. The minute you have two or more cameras you must have one camera config file per camera besides the motion.conf file. <br/> So if you have for example two cameras you need motion.conf and two camera config files. Total of 3 config files. <br/> An option that is common to all cameras can be placed in motion.conf. (You can also put all parameters in the camera files but that makes a lot of editing when you change a common thing). <br/> An option that is unique to a camera must be defined in each camera file. <br/> The first camera is defined in the first camera file called from motion.conf. The 2nd camera is defined in the 2nd camera file called from motion.conf etc. <br/> Any option defined in motion.conf will be used for all cameras except for the cameras in which the same option is defined in a camera config file. <br/> Motion reads its configuration parameters in the following sequence. If the same parameter exists more than one place the last one read wins. <br/> 1. Motion reads the configuration file motion.conf from the beginning of the file going down line by line. <br/> 2. If the option &quot;camera&quot; is defined in motion.conf, the camera configuration file(s) is/(are) read. <br/> 3. Motion continues reading the rest of the motion.conf file. Any options from here will overrule the same option previously defines in a camera config file. <br/> 4. Motion reads the command line option again overruling any previously defined options. <br/> So always call the camera config files in the end of the motion.conf file. If you define options in motion.conf AFTER the camera file calls, the same options in the camera files will never be used. So always put the camera file call at the end of motion.conf. <br/> If motion is built without specific features such as ffmpeg, mysql etc it will ignore the options that belongs to these features. You do not have to remove them or comment them out. <br/> If you run the http control command http://host:port/0/config/writeyes, motion will overwrite motion.conf and all the camera.conf files by autogenerated config files neatly formatted and only with the features included that Motion was built with. If you later re-build Motion with more features or upgrade to a new version, you can use your old config files, run the motion.conf.write command, and you will have new config files with the new options included all set to their default values. This makes upgrading very easy to do.</dd> 
<dt><b>Conversion Specifiers for Advanced Filename and Text Features</b></dt> 
<dd>The table below shows all the supported Conversion Specifiers you can use in the options text_left, text_right, snapshot_filename, jpeg_filename, ffmpeg_filename, timelapse_filename, on_event_start, on_event_end, on_picture_save, on_movie_start, on_movie_end, and on_motion_detected. <br/> In text_left and text_right you can additionally use '\n' for new line.  </dd> 
<dt><b>%a</b></dt> 
<dd>The abbreviated weekday name according to the current locale.</dd> 
<dt><b>%A</b></dt> 
<dd>The full weekday name according to the current locale.</dd> 
<dt><b>%b</b></dt> 
<dd>The abbreviated month name according to the current locale.</dd> 
<dt><b>%B</b></dt> 
<dd>The full month name according to the current locale.</dd> 
<dt><b>%c</b></dt> 
<dd>The preferred date and time representation for the current locale.</dd> 
<dt><b>%C</b></dt> 
<dd>Text defined by the text_event feature</dd> 
<dt><b>%d</b></dt> 
<dd>The day of the month as a decimal number (range 01 to 31).</dd> 
<dt><b>%D</b></dt> 
<dd>Number of pixels detected as Motion. If labelling is enabled the number is the number of pixels in the largest labelled motion area.</dd> 
<dt><b>%E</b></dt> 
<dd>Modifier: use alternative format, see below.</dd> 
<dt><b>%f</b></dt> 
<dd>File name - used in the on_picture_save, on_movie_start, on_movie_end, and sql_query features.</dd> 
<dt><b>%F</b></dt> 
<dd>Equivalent to %Y-%m-%d (the ISO 8601 date format).</dd> 
<dt><b>%h</b></dt> 
<dd>The height of the image.</dd> 
<dt><b>%H</b></dt> 
<dd>The hour as a decimal number using a 24-hour clock (range 00 to 23).</dd> 
<dt><b>%i</b></dt> 
<dd>Width of the rectangle containing the motion pixels (the rectangle that is shown on the image when locate is on).</dd> 
<dt><b>%I</b></dt> 
<dd>The hour as a decimal number using a 12-hour clock (range 01 to 12).</dd> 
<dt><b>%j</b></dt> 
<dd>The day of the year as a decimal number (range 001 to 366).</dd> 
<dt><b>%J</b></dt> 
<dd>Height of the rectangle containing the motion pixels (the rectangle that is shown on the image when locate is on).</dd> 
<dt><b>%k</b></dt> 
<dd>The hour (24-hour clock) as a decimal number (range 0 to 23); single digits are preceded by a blank. (See also %H.)</dd> 
<dt><b>%K</b></dt> 
<dd>X coordinate in pixels of the center point of motion. Origin is upper left corner.</dd> 
<dt><b>%l</b></dt> 
<dd>The hour (12-hour clock) as a decimal number (range 1 to 12); single digits are preceded by a blank. (See also %I.)</dd> 
<dt><b>%L</b></dt> 
<dd>Y coordinate in pixels of the center point of motion. Origin is upper left corner and number is positive moving downwards (I may change this soon).</dd> 
<dt><b>%m</b></dt> 
<dd>The month as a decimal number (range 01 to 12).</dd> 
<dt><b>%M</b></dt> 
<dd>The minute as a decimal number (range 00 to 59).</dd> 
<dt><b>%n</b></dt> 
<dd>Filetype as used in the on_picture_save, on_movie_start, on_movie_end, and sql_query features.</dd> 
<dt><b>%N</b></dt> 
<dd>Noise level.</dd> 
<dt><b>%o</b></dt> 
<dd>Threshold. The number of detected pixels required to trigger motion. When threshold_tune is 'on' this can be used to show the current tuned value of threshold.</dd> 
<dt><b>%p</b></dt> 
<dd>Either 'AM' or 'PM' according to the given time value, or the corresponding strings for the current locale. Noon is treated as `pm' and midnight as `am'.</dd> 
<dt><b>%P</b></dt> 
<dd>Like %p but in lowercase: `am' or `pm' or a corresponding string for the current locale.</dd> 
<dt><b>%q</b></dt> 
<dd>Picture frame number within current second. For jpeg filenames this should always be included in the filename if you save more then 1 picture per second to ensure unique filenames. It is not needed in filenames for mpegs.</dd> 
<dt><b>%Q</b></dt> 
<dd>Number of detected labels found by the despeckle feature</dd> 
<dt><b>%r</b></dt> 
<dd>The time in a.m. or p.m. notation.</dd> 
<dt><b>%R</b></dt> 
<dd>The time in 24-hour notation (%H:%M).</dd> 
<dt><b>%s</b></dt> 
<dd>The number of seconds since the Epoch, i.e., since 1970-01-01 00:00:00 UTC.</dd> 
<dt><b>%S</b></dt> 
<dd>The second as a decimal number (range 00 to 61).</dd> 
<dt><b>%t</b></dt> 
<dd>Camera ID number</dd> 
<dt><b>%T</b></dt> 
<dd>The time in 24-hour notation (%H:%M:%S).</dd> 
<dt><b>%u</b></dt> 
<dd>The day of the week as a decimal, range 1 to 7, Monday being 1. See also %w.</dd> 
<dt><b>%U</b></dt> 
<dd>The week number of the current year as a decimal number, range 00 to 53, starting with the first Sunday as the first day of week 01. See also %V and %W.</dd> 
<dt><b>%v</b></dt> 
<dd>Event number. An event is a series of motion detections happening with less than 'gap' seconds between them.</dd> 
<dt><b>%V</b></dt> 
<dd>The ISO 8601:1988 week number of the current year as a decimal number, range 01 to 53, where week 1 is the first week that has at least 4 days in the current year, and with Monday as the first day of the week. See also %U and %W.</dd> 
<dt><b>%w</b></dt> 
<dd>The day of the week as a decimal, range 0 to 6, Sunday being 0. See also %u.</dd> 
<dt><b>%W</b></dt> 
<dd>The week number of the current year as a decimal number, range 00 to 53, starting with the first Monday as the first day of week 01.</dd> 
<dt><b>%x</b></dt> 
<dd>The preferred date representation for the current locale without the time.</dd> 
<dt><b>%X</b></dt> 
<dd>The preferred time representation for the current locale without the date.</dd> 
<dt><b>%y</b></dt> 
<dd>The year as a decimal number without a century (range 00 to 99).</dd> 
<dt><b>%Y</b></dt> 
<dd>The year as a decimal number including the century.</dd> 
<dt><b>%z</b></dt> 
<dd>The time-zone as hour offset from GMT.</dd> 
<dt><b>%Z</b></dt> 
<dd>The time zone or name or abbreviation.</dd> 
<dt><b>%$</b></dt> 
<dd>The camera name.</dd> 
<dt><b>%{host}</b></dt> 
<dd>The computer host name</dd> 
<dt><b>%{fps}</b></dt> 
<dd>The frame per seconds.</dd> 
<dt><b>%{dbeventid}</b></dt> 
<dd>The id number returned from mysql_insert_id.</dd> 
<dt><b>%{ver}</b></dt> 
<dd>The version number of Motion.    </dd> 
<dt><b>More information</b></dt> 
<dd>Motion homepage: https://motion-project.github.io/ <p>Motion Guide (user and installation guide):</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Jeroen Vreeken (pe1rxq@amsat.org), Folkert van Heusden, Kenneth Lavrsen (kenneth@lavrsen.dk), Juan Angulo Moreno &lt;juan@apuntale.com&gt;, the motion-project team, and many others</p>
