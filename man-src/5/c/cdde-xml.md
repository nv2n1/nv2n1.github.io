---
title: "cdde.xml(5)"
name: "cdde-xml"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cdde-xml/"
description: "cdde.xml – Configuration file for cdde"
---

<p><b>cdde.xml</b> - Configuration file for cdde</p> <h2>DESCRIPTION</h2>
<p>When cdde is run for the first time, an example xml configuration file (~/.cdde.xml) is created for you:</p>
<p>&lt;?xml version=&quot;1.0&quot;?&gt; <br/> &lt;cdde delay=&quot;5000000&quot;&gt; <br/> &lt;drive path=&quot;/dev/cdrom&quot;&gt; <br/> &lt;audio command=&quot;echo An audio cd was inserted.&quot;/&gt; <br/> &lt;data command=&quot;echo A data cd was inserted.&quot;/&gt; <br/> &lt;dvd command=&quot;echo A dvd was inserted.&quot;/&gt; <br/> &lt;vcd command=&quot;echo A vcd was inserted.&quot;/&gt; <br/> &lt;svcd command=&quot;echo A svcd was inserted.&quot;/&gt; <br/> &lt;blank command=&quot;echo A blank cdr/dvdr was inserted.&quot;/&gt; <br/> &lt;mixed command=&quot;echo A mixed (audio/data) cd was inserted.&quot;/&gt; <br/> &lt;/drive&gt; <br/> &lt;/cdde&gt;</p>
<p>This default file is not very useful, and so I suggest you to edit it to your needs before running cdde again. You may add as many drive entries, or commands as you like. If multiple entries are found for a type of disc then all entries will be run in the order they are found.</p>
<p>The specific device in use can be passed to the command with one of the following special tags:</p>
<p> <br/> %dev% - is replaced with the device name of the cdrom that <br/> just had a disc inserted</p>
<p> <br/> %mnt% - is replaced with the listed mount point for the <br/> cdrom that just had a disc inserted</p>
<p>Note: %mnt% is determined through your fstab (usually located in /etc) file. If you do not have a listing for each &lt;drive&gt; in the fstab this will cause problems.</p>
<p>This way, you can tell your video player which device to use when playing a VCD, for example.</p>
 <h2>EXAMPLE</h2>
<p>This is an example of <b>~/.cdde.xml</b> file:</p>
<p>&lt;?xml version=&quot;1.0&quot;?&gt; <br/> &lt;cdde delay=&quot;5000000&quot;&gt; <br/> &lt;drive path=&quot;/dev/cdroms/cdrom0&quot;/&gt; <br/> &lt;audio command=&quot;xmms %mnt%&quot;/&gt; <br/> &lt;data command=&quot;mount %mnt%&quot;/&gt; <br/> &lt;dvd <br/> command=&quot;xterm -iconic -e mplayer -fs -xineramascreen 1 -dvd 1&quot;/&gt; <br/> &lt;vcd <br/> command=&quot;xterm -iconic -e mplayer -fs -xineramascreen 1 -vcd 1&quot;/&gt; <br/> &lt;svcd <br/> command=&quot;xterm -iconic -e mplayer -fs -xineramascreen 1 -vcd 1&quot;/&gt; <br/> &lt;blank command=&quot;gcombust&quot;/&gt; <br/> &lt;mixed command=&quot;mount %mnt%&quot;/&gt; <br/> &lt;/drive&gt; <br/> &lt;/cdde&gt;</p> <h2>FILES</h2>
<p>~/.cdde.xml</p> <h2>SEE ALSO</h2>
<p>cdde(1)</p> <h2>AUTHORS</h2>
<p>Eric Lathrop &lt;eric@ericlathrop.com&gt; <br/> Stanislav Maslovski &lt;stanislav.maslovski@gmail.com&gt;</p> <h2>WEBSITE</h2>
<p>For the latest release of cdde, see: <br/> http://cdde.sourceforge.net/</p>
