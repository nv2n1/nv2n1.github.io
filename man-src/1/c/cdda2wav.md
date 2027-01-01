---
title: "cdda2wav(1)"
name: "cdda2wav"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdda2wav/"
description: "icedax – a sampling utility that dumps CD audio data into wav sound files"
---

<p>icedax – a sampling utility that dumps CD audio data into wav sound files</p> <h2>SYNOPSIS</h2>
<pre><code>icedax [-c chans] [-s] [-m] [-b bits] [-r rate] [-a divider] [-t track[+endtrack]] [-i index] [-o offset] [-d duration] [-x] [-q] [-w] [-v optlist] [-V] [-Q] [-J] [-L cddbmode] [-R] [-P sectors] [-F] [-G] [-T] [-e] [-p percentage] [-n sectors] [-l buffers] [-N] [-J] [-H] [-g] [-B] [-D device] [-A auxdevice] [-I interface] [-O audiotype] [-C input-endianess] [-E output-endianess] [-M count] [-S speed] [-paranoia] [cddbp-server=servername] [cddbp-port=portnumber] [filename(s) or directories]</code></pre><h2>DESCRIPTION</h2>
<p><b>icedax</b> stands for InCrEdible Digital Audio eXtractor. It can retrieve audio tracks (<b>CDDA</b>) from CDROM drives that are capable of reading audio data digitally to the host (see README for a list of drives).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>dev=</b><i>device</i></dt> 
 
<dt><b>-D</b><i> device</i></dt> 
 
<dt><b>-device</b><i> device</i></dt> 
<dd>uses <b>device</b> as the source for CDDA reading. For example <b>/dev/cdrom</b> or <b>Bus,ID,Lun.</b> The device specification can also have influence on the selection of the driver interface (eg. on Linux). See the <b>-I</b> option for details. <p>The setting of the environment variable <b>CDDA_DEVICE</b> is overridden by this option.</p> </dd> 
<dt><b>-A</b><i> auxdevice</i></dt> 
 
<dt><b>-auxdevice</b><i> auxdevice</i></dt> 
<dd>uses <b>auxdevice</b> as CDROM drive for ioctl usage.</dd> 
<dt><b>-I</b><i> interface</i></dt> 
 
<dt><b>-interface</b><i> interface</i></dt> 
<dd>specifies the interface for CDROM access: <b>generic_scsi</b> or (on Linux, and FreeBSD systems) <b>cooked_ioctl</b>. <p>Using the <b>cooked_ioctl</b> is not recommended as this makes <b>icedax</b> mainly depend on the audio extraction quality of the operating system which is usually extremely bad.</p> </dd> 
<dt><b>-c</b><i> channels --channels</i></dt> 
<dd>uses <b>1</b> for mono, or <b>2</b> for stereo recording, or <b>s</b> for stereo recording with both channels swapped.</dd> 
<dt><b>-s --stereo</b></dt> 
<dd>sets to stereo recording.</dd> 
<dt><b>-m --mono</b></dt> 
<dd>sets to mono recording.</dd> 
<dt><b>-x --max</b></dt> 
<dd>sets maximum (CD) quality.</dd> 
<dt><b>-b</b><i> bits --bits-per-sample</i></dt> 
<dd>sets bits per sample per channel: <b>8</b>, <b>12</b> or <b>16</b>.</dd> 
<dt><b>-r</b><i> rate --rate</i></dt> 
<dd>sets rate in samples per second. Possible values are listed with the <b>-R</b> option.</dd> 
<dt><b>-a</b><i> divider --divider</i></dt> 
<dd>sets rate to 44100Hz / divider. Possible values are listed with the <b>-R</b> option.</dd> 
<dt><b>-R --dump-rates</b></dt> 
<dd>shows a list of all sample rates and their dividers.</dd> 
<dt><b>-P sectors --set-overlap</b></dt> 
<dd>sets the initial number of overlap <i>sectors</i> for jitter correction.</dd> 
<dt><b>-n</b><i> sectors --sectors-per-request</i></dt> 
<dd>reads <i>sectors</i> per request.</dd> 
<dt><b>-l</b><i> buffers --buffers-in-ring</i></dt> 
<dd>uses a ring buffer with <i>buffers</i> total.</dd> 
<dt><b>-t</b><i> track+endtrack --track</i></dt> 
<dd>selects the start track and optionally the end track.</dd> 
<dt><b>-i</b><i> index --index</i></dt> 
<dd>selects the start index.</dd> 
<dt><b>-o</b><i> offset --offset</i></dt> 
<dd>starts <i>offset</i> sectors behind start track (one sector equivalents 1/75 seconds).</dd> 
<dt><b>-O audiotype --output-format</b></dt> 
<dd>can be <i>wav</i> (for wav files) or <i>aiff</i> (for apple/sgi aiff files) or <i>aifc</i> (for apple/sgi aifc files) or <i>au</i> or <i>sun</i> (for sun .au PCM files) or <i>cdr</i> or <i>raw</i> (for headerless files to be used for cd writers).</dd> 
<dt><b>-C</b><i> endianess --cdrom-endianess</i></dt> 
<dd>sets endianess of the input samples to 'little', 'big' or 'guess' to override defaults.</dd> 
<dt><b>-E</b><i> endianess --output-endianess</i></dt> 
<dd>sets endianess of the output samples to 'little' or 'big' to override defaults.</dd> 
<dt><b>-d</b><i> duration --duration</i></dt> 
<dd>sets recording time in seconds or frames. Frames (sectors) are indicated by a 'f' suffix (like 75f for 75 sectors). <b>0</b> sets the time for whole track.</dd> 
<dt><b>-B --bulk --alltracks</b></dt> 
<dd>copies each track into a separate file.</dd> 
<dt><b>-w --wait</b></dt> 
<dd>waits for signal, then start recording.</dd> 
<dt><b>-F --find-extremes</b></dt> 
<dd>finds extreme amplitudes in samples.</dd> 
<dt><b>-G --find-mono</b></dt> 
<dd>finds if input samples are in mono.</dd> 
<dt><b>-T --deemphasize</b></dt> 
<dd>undo the effect of pre-emphasis in the input samples.</dd> 
<dt><b>-e --echo</b></dt> 
<dd>copies audio data to sound device e.g. <b>/dev/dsp</b>.</dd> 
<dt><b>-p percentage --set-pitch</b></dt> 
<dd>changes pitch of audio data copied to sound device.</dd> 
<dt><b>-v itemlist --verbose-level</b></dt> 
<dd>prints verbose information about the CD. <b>Level</b> is a list of comma separated suboptions. Each suboption controls the type of information to be reported. <table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">Suboption</td> <td style="text-align: center;">Description</td> </tr> <tr> <td style="text-align: right;">disable</td> <td>no information is given, warnings appear however</td> </tr> <tr> <td style="text-align: right;">all</td> <td>all information is given</td> </tr> <tr> <td style="text-align: right;">toc</td> <td>show table of contents</td> </tr> <tr> <td style="text-align: right;">summary</td> <td>show a summary of the recording parameters</td> </tr> <tr> <td style="text-align: right;">indices</td> <td>determine and display index offsets</td> </tr> <tr> <td style="text-align: right;">catalog</td> <td>retrieve and display the media catalog number MCN</td> </tr> <tr> <td style="text-align: right;">trackid</td> <td>retrieve and display all International Standard Recording Codes ISRC</td> </tr> <tr> <td style="text-align: right;">sectors</td> <td>show the table of contents in start sector notation</td> </tr> <tr> <td style="text-align: right;">titles</td> <td>show the table of contents with track titles (when available)</td> </tr> </table> </dd> 
<dt><b>-N --no-write</b></dt> 
<dd>does not write to a file, it just reads (for debugging purposes).</dd> 
<dt><b>-J --info-only</b></dt> 
<dd>does not write to a file, it just gives information about the disc.</dd> 
<dt><b>-L cddb mode --cddb</b></dt> 
<dd>does a cddbp album- and track title lookup based on the cddb id. The parameter cddb mode defines how multiple entries shall be handled. <table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">Parameter</td> <td style="text-align: center;">Description</td> </tr> <tr> <td style="text-align: right;">0</td> <td>interactive mode. The user selects the entry to use.</td> </tr> <tr> <td style="text-align: right;">1</td> <td>first fit mode. The first entry is taken unconditionally.</td> </tr> </table> </dd> 
<dt><b> cddbp-server=servername</b></dt> 
<dd>sets the server to be contacted for title lookups.</dd> 
<dt><b> cddbp-port=portnumber</b></dt> 
<dd>sets the port number to be used for title lookups.</dd> 
<dt><b>-H --no-infofile</b></dt> 
<dd>does not write an info file and a cddb file.</dd> 
<dt><b>-g --gui</b></dt> 
<dd>formats the output to be better parsable by gui frontends.</dd> 
<dt><b>-M count --md5</b></dt> 
<dd>enables calculation of MD-5 checksum for 'count' bytes from a beginning of a track.</dd> 
<dt><b>-S speed --speed</b></dt> 
<dd>sets the cdrom device to one of the selectable speeds for reading.</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>quiet operation, no screen output.</dd> 
<dt><b>-V --verbose-SCSI</b></dt> 
<dd>enable SCSI command logging to the console. This is mainly used for debugging.</dd> 
<dt><b>-Q --silent-SCSI</b></dt> 
<dd>suppress SCSI command error reports to the console. This is mainly used for guis.</dd> 
<dt><b>-scanbus</b></dt> 
<dd>Scan all SCSI devices on all SCSI busses and print the inquiry strings. This option may be used to find SCSI address of the CD/DVD-Recorder on a system. The numbers printed out as labels are computed by: <b>bus * 100 + target</b></dd> 
<dt><b>--devices</b></dt> 
<dd>Like -scanbus but works in a more native way, respecting the device name specification on the current operating system. See <b><a href="/docs/linux/man/1-wodim/">wodim</a>(1)</b> for details.</dd> 
<dt><b>-paranoia</b></dt> 
<dd>use the paranoia library instead of icedax's routines for reading.</dd> 
<dt><b>-h --help</b></dt> 
<dd>display version of icedax on standard output.</dd> 
<dt>Defaults depend on the</dt> 
<dd><b>Makefile</b> and <b>environment variable</b> settings (currently <b>CDDA_DEVICE</b> ).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>CDDA_DEVICE</b> is used to set the device name. The device naming is compatible with the one used by the wodim tool.</p>
<dl> 
<dt><b>CDDBP_SERVER</b></dt> 
<dd>is used for cddbp title lookups when supplied.</dd> 
<dt><b>CDDBP_PORT</b></dt> 
<dd>is used for cddbp title lookups when supplied.</dd> 
<dt><b>RSH</b></dt> 
<dd>If the <b>RSH</b> environment variable is present, the remote connection will not be created via <b><a href="/docs/linux/man/3-rcmd/">rcmd</a></b>(3) but by calling the program pointed to by <b>RSH</b>. Use e.g. <b>RSH=</b>/usr/bin/ssh to create a secure shell connection. <p>Note that this forces <b>icedax</b> to create a pipe to the <b><a href="/docs/linux/man/1-rsh/">rsh</a>(1)</b> program and disallows <b>icedax</b> to directly access the network socket to the remote server. This makes it impossible to set up performance parameters and slows down the connection compared to a <b>root</b> initiated <b><a href="/docs/linux/man/3-rcmd/">rcmd</a>(3)</b> connection.</p> </dd> 
<dt><b>RSCSI</b></dt> 
<dd>If the <b>RSCSI</b> environment variable is present, the remote SCSI server will not be the program <b>/opt/schily/sbin/rscsi</b> but the program pointed to by <b>RSCSI</b>. Note that the remote SCSI server program name will be ignored if you log in using an account that has been created with a remote SCSI server program as login shell.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>icedax</b> uses the following exit codes to indicate various degrees of success:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;">Exitcode</td> <td style="text-align: center;">Description</td> </tr> <tr> <td style="text-align: right;">0</td> <td>no errors encountered, successful operation.</td> </tr> <tr> <td style="text-align: right;">1</td> <td>usage or syntax error. icedax got inconsistent arguments.</td> </tr> <tr> <td style="text-align: right;">2</td> <td>permission (un)set errors. permission changes failed.</td> </tr> <tr> <td style="text-align: right;">3</td> <td>read errors on the cdrom/burner device encountered.</td> </tr> <tr> <td style="text-align: right;">4</td> <td>write errors while writing one of the output files encountered.</td> </tr> <tr> <td style="text-align: right;">5</td> <td>errors with soundcard handling (initialization/write).</td> </tr> <tr> <td style="text-align: right;">6</td> <td>errors with stat() system call on the read device (cooked ioctl).</td> </tr> <tr> <td style="text-align: right;">7</td> <td>pipe communication errors encountered (in forked mode).</td> </tr> <tr> <td style="text-align: right;">8</td> <td>signal handler installation errors encountered.</td> </tr> <tr> <td style="text-align: right;">9</td> <td>allocation of shared memory failed (in forked mode).</td> </tr> <tr> <td style="text-align: right;">10</td> <td>dynamic heap memory allocation failed.</td> </tr> <tr> <td style="text-align: right;">11</td> <td>errors on the audio cd medium encountered.</td> </tr> <tr> <td style="text-align: right;">12</td> <td>device open error in ioctl handling detected.</td> </tr> <tr> <td style="text-align: right;">13</td> <td>race condition in ioctl interface handling detected.</td> </tr> <tr> <td style="text-align: right;">14</td> <td>error in ioctl() operation encountered.</td> </tr> <tr> <td style="text-align: right;">15</td> <td>internal error encountered. Please report back!!!</td> </tr> <tr> <td style="text-align: right;">16</td> <td>error in semaphore operation encountered (install / request).</td> </tr> <tr> <td style="text-align: right;">17</td> <td>could not get the scsi transfer buffer.</td> </tr> <tr> <td style="text-align: right;">18</td> <td>could not create pipes for process communication (in forked mode).</td> </tr>
</table> <h2>DISCUSSION</h2>
<p><b>icedax</b> is able to read parts of an <b>audio</b> CD or <b>multimedia</b> CDROM (containing audio parts) directly digitally. These parts can be written to a file, a pipe, or to a sound device.</p>
<p><b>icedax</b> stands for <b>CDDA</b> to <b>WAV</b> (where <b>CDDA</b> stands for compact disc digital audio and <b>WAV</b> is a sound sample format introduced by MS Windows). It allows copying <b>CDDA</b> audio data from the CDROM drive into a file in <b>WAV</b> or other formats.</p>
<p>The latest versions try to get higher real-time scheduling priorities to ensure smooth (uninterrupted) operation. These priorities are available for super users and are higher than those of 'normal' processes. Thus delays are minimized.</p>
<p>If your CDROM is on device <b>DEV</b> and it is loaded with an audio CD, you may simply invoke <b>icedax dev=DEV</b> and it will create the sound file <b>audio.wav</b> recording the whole track beginning with track 1 in stereo at 16 bit at 44100 Hz sample rate, if your file system has enough space free. Otherwise recording time will be limited. For details see files <b>README</b> and <b>README.INSTALL</b></p> <h2>HINTS ON OPTIONS</h2>
<dl> 
<dt>Options</dt> 
<dd>Most of the options are used to control the format of the WAV file. In the following text all of them are described.</dd> 
<dt>Select Device</dt> 
<dd><b>-D</b><i> device</i> selects the CDROM drive device to be used. The specifier given should correspond to the selected interface (see below). <b>CHANGE!</b> For the cooked_ioctl interface this is the cdrom device descriptor as before. <b>The SCSI devices used with the generic SCSI interface however are now</b> <b>addressed with their SCSI-Bus, SCSI-Id, and SCSI-Lun instead of the generic</b> <b>SCSI device descriptor!!!</b> One example for a SCSI CDROM drive on bus 0 with SCSI ID 3 and lun 0 is -D0,3,0.</dd> 
<dt>Select Auxiliary device</dt> 
<dd><b>-A</b><i> auxdevice</i> is necessary for CD-Extra handling. For Non-SCSI-CDROM drives this is the same device as given by -D (see above). For SCSI-CDROM drives it is the CDROM drive (SCSI) device (i.e. <b>/dev/sr0</b> ) corresponding to the SCSI device (i.e. <b>0,3,0</b> ). It has to match the device used for sampling.</dd> 
<dt>Select Interface</dt> 
<dd><b>-I</b><i> interface</i> selects the CDROM drive interface. For SCSI drives use generic_scsi (cooked_ioctl may not yet be available for all devices): <b>generic_scsi</b> and <b>cooked_ioctl</b>. The first uses the generic SCSI interface, the latter uses the ioctl of the CDROM driver. The latter variant works only when the kernel driver supports <b>CDDA</b> reading. This entry has to match the selected CDROM device (see above).</dd> 
<dt>Enable echo to soundcard</dt> 
<dd><b>-e</b> copies audio data to the sound card while recording, so you hear it nearly simultaneously. The soundcard gets the same data that is recorded. This is time critical, so it works best with the <b>-q</b> option. To use <b>icedax</b> as a pseudo CD player without recording in a file you could use <b>icedax -q -e -t2 -d0 -N</b> to play the whole second track. This feature reduces the recording speed to at most onefold speed. You cannot make better recordings than your sound card can play (since the same data is used).</dd> 
<dt>Change pitch of echoed audio</dt> 
<dd><b>-p percentage</b> changes the pitch of all audio echoed to a sound card. Only the copy to the soundcard is affected, the recorded audio samples in a file remain the same. Normal pitch, which is the default, is given by 100%. Lower percentages correspond to lower pitches, i.e. -p 50 transposes the audio output one octave lower. See also the script <b>pitchplay</b> as an example. This option was contributed by Raul Sobon.</dd> 
<dt>Select mono or stereo recording</dt> 
<dd><b>-m</b> or <b>-c 1</b> selects mono recording (both stereo channels are mixed), <b>-s</b> or <b>-c 2</b> or <b>-c s</b> selects stereo recording. Parameter s will swap both sound channels.</dd> 
<dt>Select maximum quality</dt> 
<dd><b>-x</b> will set stereo, 16 bits per sample at 44.1 KHz (full CD quality). Note that other format options given later can change this setting.</dd> 
<dt>Select sample quality</dt> 
<dd><b>-b 8</b> specifies 8 bit (1 Byte) for each sample in each channel; <b>-b 12</b> specifies 12 bit (2 Byte) for each sample in each channel; <b>-b 16</b> specifies 16 bit (2 Byte) for each sample in each channel (Ensure that your sample player or sound card is capable of playing 12-bit or 16-bit samples). Selecting 12 or 16 bits doubles file size. 12-bit samples are aligned to 16-bit samples, so they waste some disk space.</dd> 
<dt>Select sample rate</dt> 
<dd><b>-r</b><i> samplerate</i> selects a sample rate. <i>samplerate</i> can be in a range between 44100 and 900. Option <b>-R</b> lists all available rates.</dd> 
<dt>Select sample rate divider</dt> 
<dd><b>-a</b><i> divider</i> selects a sample rate divider. <i>divider</i> can be minimally 1 and maximally 50.5 and everything between in steps of 0.5. Option <b>-R</b> lists all available rates.</dd> 
 
<dd>To make the sound smoother at lower sampling rates, <b>icedax</b> sums over <i>n</i> samples (where <i>n</i> is the specific dividend). So for 22050 Hertz output we have to sum over 2 samples, for 900 Hertz we have to sum over 49 samples. This cancels higher frequencies. Standard sector size of an audio CD (ignoring additional information) is 2352 Bytes. In order to finish summing for an output sample at sector boundaries the rates above have to be chosen. Arbitrary sampling rates in high quality would require some interpolation scheme, which needs much more sophisticated programming.</dd> 
<dt>List a table of all sampling rates</dt> 
<dd><b>-R</b> shows a list of all sample rates and their dividers. Dividers can range from 1 to 50.5 in steps of 0.5.</dd> 
<dt>Select start track and optionally end track</dt> 
<dd><b>-t</b><i> n+m</i> selects <b>n</b> as the start track and optionally <b>m</b> as the last track of a range to be recorded. These tracks must be from the table of contents. This sets the track where recording begins. Recording can advance through the following tracks as well (limited by the optional end track or otherwise depending on recording time). Whether one file or different files are then created depends on the <b>-B</b> option (see below).</dd> 
<dt>Select start index</dt> 
<dd><b>-i</b><i> n</i> selects the index to start recording with. Indices other than 1 will invoke the index scanner, which will take some time to find the correct start position. An offset may be given additionally (see below).</dd> 
<dt>Set recording time</dt> 
<dd><b>-d n</b> sets recording time to <i>n</i> seconds or set recording time for whole track if <i>n</i> is zero. In order to specify the duration in frames (sectors) also, the argument can have an appended 'f'. Then the numerical argument is to be taken as frames (sectors) rather than seconds. Please note that if track ranges are being used they define the recording time as well thus overriding any <b>-d</b> option specified times.</dd> 
 
<dd>Recording time is defined as the time the generated sample will play (at the defined sample rate). Since it's related to the amount of generated samples, it's not the time of the sampling process itself (which can be less or more). It's neither strictly coupled with the time information on the audio CD (shown by your hifi CD player). Differences can occur by the usage of the <b>-o</b> option (see below). Notice that recording time will be shortened, unless enough disk space exists. Recording can be aborted at anytime by pressing the break character (signal SIGQUIT). <br/> .IP &quot;Record all tracks of a complete audio CD in separate files&quot; <b>-B</b> copies each track into a separate file. A base name can be given. File names have an appended track number and an extension corresponding to the audio format. To record all audio tracks of a CD, use a sufficient high duration (i.e. -d99999).</dd> 
<dt>Set start sector offset</dt> 
<dd><b>-o</b><i> sectors</i> increments start sector of the track by <i>sectors</i>. By this option you are able to skip a certain amount at the beginning of a track so you can pick exactly the part you want. Each sector runs for 1/75 seconds, so you have very fine control. If your offset is so high that it would not fit into the current track, a warning message is issued and the offset is ignored. Recording time is not reduced. (To skip introductory quiet passages automagically, use the <b>-w</b> option see below.)</dd> 
<dt>Wait for signal option</dt> 
<dd><b>-w</b> Turning on this option will suppress all silent output at startup, reducing possibly file size. <b>icedax</b> will watch for any signal in the output signal and switches on writing to file.</dd> 
<dt>Find extreme samples</dt> 
<dd><b>-F</b> Turning on this option will display the most negative and the most positive sample value found during recording for both channels. This can be useful for readjusting the volume. The values shown are not reset at track boundaries, they cover the complete sampling process. They are taken from the original samples and have the same format (i.e. they are independent of the selected output format).</dd> 
<dt>Find if input samples are in mono</dt> 
<dd><b>-G</b> If this option is given, input samples for both channels will be compared. At the end of the program the result is printed. Differences in the channels indicate stereo, otherwise when both channels are equal it will indicate mono.</dd> 
<dt>Undo the pre-emphasis in the input samples</dt> 
<dd><b>-T</b> Some older audio CDs are recorded with a modified frequency response called pre-emphasis. This is found mostly in classical recordings. The correction can be seen in the flags of the Table Of Contents often. But there are recordings, that show this setting only in the subchannels. If this option is given, the index scanner will be started, which reads the q-subchannel of each track. If pre-emphasis is indicated in the q-subchannel of a track, but not in the TOC, pre-emphasis will be assumed to be present, and subsequently a reverse filtering is done for this track before the samples are written into the audio file.</dd> 
<dt>Set audio format</dt> 
<dd><b>-O audiotype</b> can be <i>wav</i> (for wav files) or <i>au</i> or <i>sun</i> (for sun PCM files) or <i>cdr</i> or <i>raw</i> (for headerless files to be used for cd writers). All file samples are coded in linear pulse code modulation (as done in the audio compact disc format). This holds for all audio formats. Wav files are compatible to Wind*ws sound files, they have lsb,msb byte order as being used on the audio cd. The default filename extension is '.wav'. Sun type files are not like the older common logarithmically coded .au files, but instead as mentioned above linear PCM is used. The byte order is msb,lsb to be compatible. The default filename extension is '.au'. The AIFF and the newer variant AIFC from the Apple/SGI world store their samples in bigendian format (msb,lsb). In AIFC no compression is used. Finally the easiest 'format', the cdr aka raw format. It is done per default in msb,lsb byte order to satisfy the order wanted by most cd writers. Since there is no header information in this format, the sample parameters can only be identified by playing the samples on a soundcard or similar. The default filename extension is '.cdr' or '.raw'.</dd> 
<dt>Select cdrom drive reading speed</dt> 
<dd><b>-S speed</b> allows to switch the cdrom drive to a certain level of speed in order to reduce read errors. The argument is transfered verbatim to the drive. Details depend very much on the cdrom drives. An argument of 0 for example is often the default speed of the drive, a value of 1 often selects single speed.</dd> 
<dt>Enable MD5 checksums</dt> 
<dd><b>-M count</b> enables calculation of MD-5 checksum for 'count' bytes from the beginning of a track. This was introduced for quick comparisons of tracks.</dd> 
<dt>Use Monty's libparanoia for reading of sectors</dt> 
<dd><b>-paranoia</b> selects an alternate way of extracting audio sectors. Monty's library is used with the following default options: <p>PARANOIA_MODE_FULL, but without PARANOIA_MODE_NEVERSKIP</p> <p>for details see Monty's libparanoia documentation. In this case the option <b>-P</b> has no effect.</p> </dd> 
<dt>Do linear or overlapping reading of sectors</dt> 
<dd>(This applies unless option <b>-paranoia</b> is used.) <b>-P sectors</b> sets the given number of sectors for initial overlap sampling for jitter correction. Two cases are to be distinguished. For nonzero values, some sectors are read twice to enable icedax's jitter correction. If an argument of zero is given, no overlap sampling will be used. For nonzero overlap sectors icedax dynamically adjusts the setting during sampling (like cdparanoia does). If no match can be found, icedax retries the read with an increased overlap. If the amount of jitter is lower than the current overlapped samples, icedax reduces the overlap setting, resulting in a higher reading speed. The argument given has to be lower than the total number of sectors per request (see option <i>-n</i> below). Icedax will check this setting and issues a error message otherwise. The case of zero sectors is nice on low load situations or errorfree (perfect) cdrom drives and perfect (not scratched) audio cds.</dd> 
<dt>Set the transfer size</dt> 
<dd><b>-n sectors</b> will set the transfer size to the specified sectors per request.</dd> 
<dt>Set number of ring buffer elements</dt> 
<dd><b>-l buffers</b> will allocate the specified number of ring buffer elements.</dd> 
<dt>Set endianess of input samples</dt> 
<dd><b>-C endianess</b> will override the default settings of the input format. Endianess can be set explicitly to &quot;little&quot; or &quot;big&quot; or to the automatic endianess detection based on voting with &quot;guess&quot;.</dd> 
<dt>Set endianess of output samples</dt> 
<dd><b>-E endianess</b> (endianess can be &quot;little&quot; or &quot;big&quot;) will override the default settings of the output format.</dd> 
<dt>Verbose option</dt> 
<dd><b>-v itemlist</b> prints more information. A list allows selection of different information items. <p><b>disable</b> keeps quiet</p> <p><b>toc</b> displays the table of contents</p> <p><b>summary</b> displays a summary of recording parameters</p> <p><b>indices</b> invokes the index scanner and displays start positions of indices</p> <p><b>catalog</b> retrieves and displays a media catalog number</p> <p><b>trackid</b> retrieves and displays international standard recording codes</p> <p><b>sectors</b> displays track start positions in absolute sector notation</p> <p>To combine several requests just list the suboptions separated with commas.</p> </dd> 
<dt>The table of contents</dt> 
<dd>The display will show the table of contents with number of tracks and total time (displayed in <i>mm</i>:<i>ss</i>.<i>hh</i> format, <i>mm</i>=minutes, <i>ss</i>=seconds, <i>hh</i>=rounded 1/100 seconds). The following list displays track number and track time for each entry. The summary gives a line per track describing the type of the track. <p> <br/> <b>track preemphasis copypermitted tracktype chans</b></p> <p>The <b>track</b> column holds the track number. <b>preemphasis</b> shows if that track has been given a non linear frequency response. NOTE: You can undo this effect with the <b>-T</b> option. <b>copy-permitted</b> indicates if this track is allowed to copy. <b>tracktype</b> can be data or audio. On multimedia CDs (except hidden track CDs) both of them should be present. <b>channels</b> is defined for audio tracks only. There can be two or four channels.</p> </dd> 
<dt>No file output</dt> 
<dd><b>-N</b> this debugging option switches off writing to a file.</dd> 
<dt>No infofile generation</dt> 
<dd><b>-H</b> this option switches off creation of an info file and a cddb file.</dd> 
<dt>Generation of simple output for gui frontends</dt> 
<dd><b>-g</b> this option switches on simple line formatting, which is needed to support gui frontends (like xcd-roast).</dd> 
<dt>Verbose SCSI logging</dt> 
<dd><b>-V</b> this option switches on logging of SCSI commands. This will produce a lot of output (when SCSI devices are being used). This is needed for debugging purposes. The format is the same as being used with the cdrecord program from Joerg Schilling or the wodim tool. See there for details.</dd> 
<dt>Quiet option</dt> 
<dd><b>-q</b> suppresses all screen output except error messages. That reduces cpu time resources.</dd> 
<dt>Just show information option</dt> 
<dd><b>-J</b> does not write a file, it only prints information about the disc (depending on the <b>-v</b> option). This is just for information purposes.</dd>
</dl> <h2>CDDBP support</h2>
<dl> 
<dt>Lookup album and track titles option</dt> 
<dd><b>-L cddbp mode</b> Icedax tries to retrieve performer, album-, and track titles from a cddbp server. The default server right now is 'freedb.freedb.org'. It is planned to have more control over the server handling later. The parameter defines how multiple entries are handled:</dd>
</dl>
<p>0	interactive mode, the user chooses one of the entries.</p>
<p>1	take the first entry without asking.</p>
<dl> 
<dt>Set server for title lookups</dt> 
<dd><b>cddbp-server servername</b> When using -L or --cddb, the server being contacted can be set with this option.</dd> 
<dt>Set portnumber for title lookups</dt> 
<dd><b>cddbp-port portnumber</b> When using -L or --cddb, the server port being contacted can be set with this option.</dd>
</dl> <h2>HINTS ON USAGE</h2>
<p>Don't create samples you cannot read. First check your sample player software and sound card hardware. I experienced problems with very low sample rates (stereo &lt;= 1575 Hz, mono &lt;= 3675 Hz) when trying to play them with standard WAV players for sound blaster (maybe they are not legal in <b>WAV</b> format). Most CD-Writers insist on audio samples in a bigendian format. Now icedax supports the <b>-E endianess</b> option to control the endianess of the written samples.</p>
<p>If your hardware is fast enough to run icedax uninterrupted and your CD drive is one of the 'perfect' ones, you will gain speed when switching all overlap sampling off with the <b>-P 0</b> option. Further fine tuning can be done with the <b>-n sectors</b> option. You can specify how much sectors should be requested in one go.</p>
<p>Icedax supports <b>pipes</b> now. Use a filename of <b>-</b> to let icedax output its samples to standard output.</p>
<p>Conversion to other sound formats can be done using the <b>sox</b> program package (although the use of <b>sox -x</b> to change the byte order of samples should be no more necessary; see option <b>-E</b> to change the output byteorder).</p>
<p>If you want to sample more than one track into different files in one run, this is currently possible with the <b>-B</b> option. When recording time exceeds the track limit a new file will be opened for the next track.</p> <h2>FILES</h2>
<p>Icedax can generate a lot of files for various purposes.</p>
<p>Audio files:</p>
<p>There are audio files containing samples with default extensions These files are not generated when option (-N) is given. Multiple files may be written when the bulk copy option (-B) is used. Individual file names can be given as arguments. If the number of file names given is sufficient to cover all included audio tracks, the file names will be used verbatim. Otherwise, if there are less file names than files needed to write the included tracks, the part of the file name before the extension is extended with '_dd' where dd represents the current track number.</p>
<p>Cddb and Cdindex files:</p>
<p>If icedax detects cd-extra or cd-text (album/track) title information, then .cddb and .cdindex files are generated unless suppressed by the option -H. They contain suitable formatted entries for submission to audio cd track title databases in the internet. The CDINDEX and CDDB(tm) systems are currently supported. For more information please visit www.musicbrainz.org and www.freedb.com.</p>
<p>Inf files:</p>
<p>The inf files are describing the sample files and the part from the audio cd, it was taken from. They are a means to transfer information to a cd burning program like wodim. For example, if the original audio cd had pre-emphasis enabled, and icedax -T did remove the pre-emphasis, then the inf file has pre-emphasis not set (since the audio file does not have it anymore), while the .cddb and the .cdindex have pre-emphasis set as the original does.</p> <h2>WARNING</h2>
<p><b>IMPORTANT:</b> it is prohibited to sell copies of copyrighted material by noncopyright holders. This program may not be used to circumvent copyrights. The user acknowledges this constraint when using the software.</p> <h2>BUGS</h2>
<p>Generation of md5 checksums is currently broken.</p>
<p>Performance may not be optimal on slower systems.</p>
<p>The index scanner may give timeouts.</p>
<p>The resampling (rate conversion code) uses polynomial interpolation, which is not optimal.</p>
<p>Icedax should use threads.</p>
<p>Icedax currently cannot sample hidden audio tracks (track 1 index 0).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks goto Project MODE (http://www.mode.net/) and Fraunhofer Institut fuer integrierte Schaltungen (FhG-IIS) (http://www.iis.fhg.de/) for financial support. Plextor Europe and Ricoh Japan provided cdrom disk drives and cd burners which helped a lot to develop this software. Rammi has helped a lot with the debugging and showed a lot of stamina when hearing 100 times the first 16 seconds of the first track of the Krupps CD. Libparanoia contributed by Monty (Christopher Montgomery) xiphmont@mit.edu.</p> <h2>AUTHOR</h2>
<p>Heiko Eissfeldt heiko@colossus.escape.de</p>
<p>This manpage describes the program implementation of <b>icedax</b> as shipped by the cdrkit distribution. See <b>http://alioth.debian.org/projects/debburn/</b> for details. It is a spinoff from the original program cdda2wav as distributed in the cdrtools package [1]. However, the cdrtools developers are not involved in the development of this spinoff and therefore shall not be made responsible for any problem caused by it. Do not try to get support for this program by contacting the original authors.</p>
<p>If you have support questions, send them to</p>
<p><b>debburn-devel@lists.alioth.debian.org</b> <br/>
</p>
<p>If you have definitely found a bug, send a mail to this list or to</p>
<p><b>submit@bugs.debian.org</b> <br/>
</p>
<p>writing at least a short description into the Subject and &quot;Package: cdrkit&quot; into the first line of the mail body.</p>
 <h2>DATE</h2>
<p>26 Sep 2006</p>
 <h2>SOURCES</h2>
<p>[1] Cdrtools 2.01.01a08 from May 2006, http://cdrecord.berlios.de</p>
