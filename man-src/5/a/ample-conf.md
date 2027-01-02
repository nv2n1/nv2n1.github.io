---
title: "ample.conf(5)"
name: "ample-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-ample-conf/"
description: "ample.conf – configuration file for Ample"
---

<p>ample.conf – configuration file for Ample</p>
 <h2>DESCRIPTION</h2>
<p>This file, by default <i>/etc/ample.conf</i>, is read by Ample at startup. There are three categories of values than can be defined: strings, numbers and boolean values. Valid boolean values are (case insensitive) yes, no, true and false. Lines that start with # are considered to be comments and ignored.</p>
 <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre># An example of a Ample config file
#
# Port number to use
port = 1234
# Should files be ordered when playing a mixed stream?
order = true
# Amount of simultaneous clients allowed
clients = 5
# Path to logfile if syslog isn't used
logfile = /var/log/ample
# Path(s) to MP3 dir/file or M3U file
mp3path = /home/mp3
mp3path = /home/moremp3/zztop.mp3
mp3path = /home/favourites.m3u
# Path to the HTML file to use as a template
htmlfile = /etc/ample.html
# Should the MP3 dir(s) be recursively scanned?
recursive = true
# Name of the server 
# (displayed to clients here and there)
servername = Ample
# Address of the server 
# (only if your server can't be resolved)
serveraddress = 192.168.0.1
# Username and password, if these are specified, Ample
# will automatically ask for username/password
username = MusicLover
password = Pekaboo
# Filter to pass each music file through
# (before they are sent to the client)
filter = /usr/bin/lame -b64 --quiet &quot;@FPATH@&quot; -
# The end
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>port=</b><i>NUM</i></dt> 
<dd>Listen to TCP port <i>NUM</i>, default is 1234.</dd> 
<dt><b>order=</b><i>BOOL</i></dt> 
<dd>When a list of files is requested, and this option is <b>TRUE</b>, play them in alphabetical order.</dd> 
<dt><b>clients=</b><i>NUM</i></dt> 
<dd>Allow a maximum of <i>NUM</i> clients to be connected at the same time.</dd> 
<dt><b>logfile=</b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> as logfile if <b>syslogd</b>(8) isn't used.</dd> 
<dt><b>mp3path=</b><i>PATH</i></dt> 
<dd>These are path(s) to files or directories that Ample can use to populate it's list of MP3's. If <i>PATH</i> is a directory, all files (possibly recursively, see the <b>-n</b> option above) will be added. If <i>PATH</i> is a regular file ending with .mp3 it will be added and if it is a regular file ending with .m3u (MP3 playlist) the files listed in it will be added. You can specify several paths by adding several <b>mp3path=</b><i>PATH</i> lines to this config file.</dd> 
<dt><b>htmlfile=</b><i>FILE</i></dt> 
<dd>This is the path to the file which Ample should use as it's base for creating HTML pages. See <b>ample.html</b>(5) for more information.</dd> 
<dt><b>recursive=</b><i>BOOL</i></dt> 
<dd>If <b>TRUE</b>, all directories that Ample index:es will be scanned recursively (meaning that all subdirs will be checked for files as well)</dd> 
<dt><b>servername=</b><i>STRING</i></dt> 
<dd>The name of the server will be set to <i>STRING</i> instead of &quot;Ample&quot; (the servername is displayed to clients in various places).</dd> 
<dt><b>serveraddress=</b><i>STRING</i></dt> 
<dd><i>STRING</i> should be the IP address of the server where Ample is run. This is only needed if DNS resolving your server, for some reason, doesn't work.</dd> 
<dt><b>username=</b><i>STRING</i></dt> 
<dd>If both username and password is specified in the config file, HTTP authentication will be enabled. This means that if a client wants to connect to ample, it must do so with a username and password in order to be granted access. If username or password is missing, HTTP authentication will be disabled.</dd> 
<dt><b>password=</b><i>STRING</i></dt> 
<dd>See the description of username above.</dd> 
<dt><b>filter=</b><i>STRING</i></dt> 
<dd>Specifies an optional filter to run each file through before it is sent to the client. As an example, this could be used to downgrade the bitrate of a music file if you have a lousy net connection but lots of CPU cycles to spare. If <i>STRING</i> contains the word @FPATH@ it will be replaced with the absolute path of the file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>David Härdeman &lt;david@2gen.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>ample</b>(1), <b>ample.html</b>(5)</p>
