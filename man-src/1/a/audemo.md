---
title: "audemo(1)"
name: "audemo"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audemo/"
description: "audemo – Network Audio System record and play demo"
---

<p>audemo – Network Audio System record and play demo</p> <h2>SYNOPSIS</h2>
<pre><code>audemo [-audio servername] [-toolkitoption ...] [directory]</code></pre><h2>DESCRIPTION</h2>
<p><i>audemo</i> provides an X-based window-oriented user interface to the Network Audio System service. It allows the user to play pre-recorded sound files, record new sound files and to manipulate Network Audio System buckets.</p> <h2>AUDEMO AND THE ATHENA WIDGET SET</h2>
<p><i>audemo</i> uses the X Toolkit Intrinsics and the Athena Widget Set. For more information, see the Athena Widget Set documentation.</p> <h2>SCREEN LAYOUT</h2>
<p><i>audemo</i> starts out with a single window divided into several areas:</p>
<dl> 
<dt><b>o</b></dt> 
<dd>A collection of command buttons.</dd> 
<dt><b>o</b></dt> 
<dd>A left and right level meter.</dd> 
<dt><b>o</b></dt> 
<dd>A volume indicator and control slider.</dd> 
<dt><b>o</b></dt> 
<dd>An information window.</dd> 
<dt><b>o</b></dt> 
<dd>An editable field containing the directory to be searched for sound files.</dd> 
<dt><b>o</b></dt> 
<dd>An editable field containing a list of sound files to search for.</dd> 
<dt><b>o</b></dt> 
<dd>A window containing the list of sound files that may be selected for playing or loading into buckets.</dd>
</dl> <h2>PLAYING A SOUND FILE</h2>
<p>To play a sound file you must first select it from the list of files in the file window. You can control which files are listed in this window by editing the <i>Directory</i> and/or <i>Template</i> fields and clicking on the <i>Rescan</i> button. To select a file, single-click on the filename. This will highlight the filename and display information about the file in the information window. The information displayed includes:</p>
<dl> 
<dt><b>Filename</b></dt> 
<dd>The full pathname of the file.</dd> 
<dt><b>File Format</b></dt> 
<dd>The file format of the audio file.</dd> 
<dt><b>Data Format</b></dt> 
<dd>The encoding format of the audio data.</dd> 
<dt><b>Tracks</b></dt> 
<dd>The number of tracks of audio data.</dd> 
<dt><b>Frequency</b></dt> 
<dd>The frequency at which the audio data was sampled.</dd> 
<dt><b>Duration</b></dt> 
<dd>The duration of the audio data in seconds.</dd> 
<dt><b>Text</b></dt> 
<dd>Any text information stored in the file.</dd>
</dl>
<p>Once the file has been selected, you can start it playing by clicking on the <i>Play</i> command button. A shortcut for playing a file is to double-click on the file name. This will select the file and start it playing. When a file is playing, the <i>Play</i> command button is highlighted. To stop the playing of a file, click on the highlighted <i>Play</i> button. To enable the left and right level meters, click on the <i>Meter</i> button before starting to play the file. To disable the left and right level meters, click again on the highlighted <i>Meter</i> button. To adjust the volume level, use the volume slider.</p> <h2>RECORDING TO A FILE</h2>
<p><i>audemo</i> can record sound files in any supported file and data format. To record a sound file you must first bring up the record window by clicking on the <i>Record</i> command button. This will bring up a window containing the following fields and controls:</p>
<dl> 
<dt><b>Filename</b></dt> 
<dd>The name of the file you wish to create. Unless a path is specified here, the file will be created in the current directory.</dd> 
<dt><b>File Format</b></dt> 
<dd>A menu of file formats.</dd> 
<dt><b>Data Format</b></dt> 
<dd>A menu of data formats. Note that each file format does not necessarily support all of the data formats listed.</dd> 
<dt><b>Max Duration</b></dt> 
<dd>See <b>RECORDING TO A BUCKET</b>.</dd> 
<dt><b>Read Only</b></dt> 
<dd>See <b>RECORDING TO A BUCKET</b>.</dd> 
<dt><b>Frequency</b></dt> 
<dd>The sampling rate (in hertz) for the recording. Higher sampling rates yield better quality sound but take up more disk and memory space. Common sampling rates are 8000 (good for voice annotations), 11000, 22000, and 44000.</dd> 
<dt><b>Mic(rophone)</b></dt> 
<dd>This button tells the audio server if you've got a microphone attached to the audio input jack. Clicking this button will highlight it and cause the audio server to boost the input gain to a level suitable for recording with a microphone.</dd> 
<dt><b>Comment</b></dt> 
<dd>Text (such as a description) you wish to put into the audio file.</dd> 
<dt><b>Gain</b></dt> 
<dd>This slider is used to adjust the recording gain level.</dd> 
<dt><b>Record</b></dt> 
<dd>This button starts or stops the recording.</dd> 
<dt><b>Monitor</b></dt> 
<dd>This button enables or disables monitoring.</dd> 
<dt><b>New Bucket</b></dt> 
<dd>See <b>RECORDING TO A BUCKET</b>.</dd> 
<dt><b>Dismiss</b></dt> 
<dd>This button stops recording and monitoring and closes the record window.</dd>
</dl>
<p>Once you have selected the filename, file and data formats, frequency, mic level, comment and gain, you are ready to record. To listen in on the audio that will be recorded you can click on the <i>Monitor</i> button. This will direct all the audio received from the audio input jack to be played on the speaker. When you're ready to record, click on the <i>Record</i> button. All the audio received from the audio input jack will now be recorded into the file. The recording will continue until you click on the <i>Record</i> button again or click on the <i>Dismiss</i> button. <b>NOTE:</b> Audio data can accumulate very rapidly, especially at high sampling rates, resulting in large files.</p> <h2>BUCKETS</h2>
<p>The Network Audio System service provides the capability to create server resident sound objects called <i>buckets</i>. <i>audemo</i> allows the user to create <i>buckets</i>, record into them, play from them, load them with data from a file and dump their contents into a file. Note that buckets created by <i>audemo</i> are destroyed when <i>audemo</i> is terminated. These options are available when you bring up the buckets window by clicking on the <i>Buckets</i> button in the main window. The buckets windows is divided into two areas:</p>
<dl> 
<dt><b>o</b></dt> 
<dd>A collection of command buttons.</dd> 
<dt><b>o</b></dt> 
<dd>A table of buckets currently accessible. This table contains the following columns:</dd>
</dl> <dl> 
<dt><b>Description</b></dt> 
<dd>The text description.</dd> 
<dt><b>Duration</b></dt> 
<dd>The duration of the audio data in seconds.</dd> 
<dt><b>Tracks</b></dt> 
<dd>The number of tracks of audio data.</dd> 
<dt><b>Frequency</b></dt> 
<dd>The frequency at which the audio data was sampled.</dd> 
<dt><b>Format</b></dt> 
<dd>A code letter indicating the encoding format of the audio data. A key to the format code letters can be displayed by clicking on the <i>Format Key</i> button.</dd> 
<dt><b>Access</b></dt> 
<dd>A combination of code letters indicating the access mode of the bucket. A key to the access code letters can be displayed by clicking on the <i>Access Key</i> button.</dd>
</dl> <h2>CREATING A BUCKET FROM A FILE</h2>
<p>To create a bucket from from an audio data file, select the filename from the list of files in the file window then click the <i>Load</i> button in the buckets window. The first line of the buckets table should now contain the information about the newly created bucket.</p> <h2>PLAYING FROM A BUCKET</h2>
<p>To play a bucket, select the bucket you wish to play by clicking on it's information in the buckets table. The entry you click on should be highlighted. Then click on the <i>Play</i> button in the buckets window. A shortcut for playing from a bucket is to double-click on the bucket information. This will select the bucket and start playing from it. To stop the playing of a bucket, click on the highlighted <i>Play</i> button in the buckets window. The level meters and volume level can be controlled in the same way as when playing from a file.</p> <h2>RECORDING TO A BUCKET</h2>
<p>To record into a new bucket, click on the <i>Record</i> button in the buckets window. This will bring up the record window. This record window is the same as the one used for recording to files. Instead of specifying a filename, in the <i>Max Duration</i> field, enter the maximum duration (in seconds) of data that the bucket is to hold. Clicking on the <i>Read Only</i> button will prevent other applications from writing into or destroying the bucket. The frequency, mic level, format and comment are used in the same way as when recording to files. Once all of the fields are set appropriately, click the <i>New Buckett</i> button. This will create a new bucket according to the specifications given. The first line of the buckets table should now contain the information about the newly created bucket. To begin recording into the bucket, select the bucket by clicking on it's information in the buckets table. Then click the <i>Record</i> button in the record window. All the audio received from the audio input jack will now be recorded into the bucket. The recording will continue until you click on the <i>Record</i> button again, click on the <i>Dismiss</i> or the bucket is filled. The <i>Gain</i> slider and the <i>Monitor</i> button operate the same as when recording to a file.</p> <h2>SAVING A BUCKET TO A FILE</h2>
<p>To save a bucket to a file, first select the bucket by clicking on its information in the buckets table. Then click on the <i>Save</i> button in the buckets window. A dialog box will pop up prompting you for the name of the file in which to save the bucket data, and the file format. The data format used will be that of the bucket. Note that each file format may only support selected data formats. If no path is given in the filename, the file will be created in the current directory. Clicking on <i>Ok</i> or pressing the <b>RETURN</b> key will cause the file to be created and the data from the bucket to be written to the file.</p> <h2>DELETING A BUCKET</h2>
<p>To delete a bucket, first select the bucket by clicking on it's information in the buckets table. Then click on the <i>Delete</i> button in the buckets window. If the <i>audemo</i> has the appropriate access permissions for the bucket, the bucket will be deleted and it's information will be removed from the bucket table.</p> <h2>EXITING AUDEMO</h2>
<p>Clicking on the <i>Quit</i> button will cause <i>audemo</i> to exit, stopping any playing or recording operations and destroying any buckets that were created.</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>-audio</b> <i>servername</i></dt> 
<dd>This option specifies the Network Audio System server to which <i>audemo</i> should connect.</dd> 
<dt><i>directory</i></dt> 
<dd>The directory name that <i>audemo</i> will use to build the list of selectable file names. When <i>directory</i> is not specified on the command line, the current working directory is used.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In the following example, in a <i>TCP/IP</i> network, <i>mcxterm</i> is the name of the desktop machine running the audio server. The default port is <i>8000</i> and sound files are located in <i>~/snd</i>:</p>
<dl> 
 
<dd>audemo -audio tcp/mcxterm:8000 ~/snd</dd>
</dl>
<p>In the following example, the shortened form of the audio server name is used and sound files from the current working directory will be used:</p>
<dl> 
 
<dd>audemo -audio mcxterm:0</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>In addition to the standard toolkit environment variables, the following environment variables are used by <i>audemo</i>:</p>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This variable specifies the default audio server to contact if <i>-audio</i> is not specified on the command line. If this variable is not set and the <i>-audio</i> is not specified on the command line, <i>audemo</i> will attempt to connect to the audio server running on the X Window System display.</dd>
</dl> <h2>BUGS</h2>
<p>Warning: audemo is the xterm of the Network Audio System. It was written to test features as the Network Audio System was being developed. It was also the author's first Xt program. Consequently, it's pretty ugly and should be completely re-written from scratch.</p> <h2>SEE ALSO</h2>
<p>nas(1), X(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
