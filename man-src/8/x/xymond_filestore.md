---
title: "xymond_filestore(8)"
name: "xymond_filestore"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymond_filestore/"
description: "xymond_filestore – xymond worker module for storing Xymon data"
---

<p>xymond_filestore – xymond worker module for storing Xymon data</p> <h2>SYNOPSIS</h2>
<pre><code>xymond_channel --channel=status xymond_filestore --status [options]
xymond_channel --channel=data xymond_filestore --data [options]
xymond_channel --channel=notes xymond_filestore --notes [options]
xymond_channel --channel=enadis xymond_filestore --enadis [options]</code></pre><h2>DESCRIPTION</h2>
<p>xymond_filestore is a worker module for xymond, and as such it is normally run via the <i>xymond_channel(8)</i> program. It receives xymond messages from a xymond channel via stdin, and stores these in the filesystem in a manner that is compatible with the Big Brother daemon, bbd.</p>
<p>This program can be started multiple times, if you want to store messages for more than one channel.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--status</dt> 
<dd>Incoming messages are &quot;status&quot; messages, they will be stored in the $XYMONRAWSTATUSDIR/ directory. If you are using <i>xymon(7)</i> throughout your Xymon server, you will not need to run this module to save status messages, unless you have a third-party add-on that reads the status-logs directly. This module is NOT needed to get trend graphs, you should run the <i>xymond_rrd(8)</i> module instead.  </dd> 
<dt>--data</dt> 
<dd>Incoming messages are &quot;data&quot; messages, they will be stored in the $XYMONDATADIR directory. This module is not needed, unless you have a third-party module that processes the data-files. This module is NOT needed to get trend graphs, you should run the <i>xymond_rrd(8)</i> module instead.  </dd> 
<dt>--notes</dt> 
<dd>Incoming messages are &quot;notes&quot; messages, they will be stored in the $XYMONNOTESDIR directory. This modules is only needed if you want to allow people to remotely update the notes-files available on the Xymon webpages.  </dd> 
<dt>--enadis</dt> 
<dd>Incoming messages are enable/disable messages, they will update files in the $XYMONDISABLEDDIR directory. This is only needed if you have third-party add-ons that use these files.  </dd> 
<dt>--dir=DIRECTORY</dt> 
<dd>Overrides the default output directory.  </dd> 
<dt>--html</dt> 
<dd>Used together with &quot;--status&quot;. Tells xymond_filestore to also save an HTML version of the status-log. Should not be used unless you must run with &quot;XYMONLOGSTATUS=static&quot;.  </dd> 
<dt>--htmldir=DIRECTORY</dt> 
<dd>The directory where HTML-versions of the status logs are stored. Default: $XYMONHTMLSTATUSDIR  </dd> 
<dt>--htmlext=.EXT</dt> 
<dd>Set the filename extension for generated HTML files. By default, HTML files are saved with a &quot;.html&quot; extension.  </dd> 
<dt>--multigraphs=TEST1[,TEST2]</dt> 
<dd>This causes xymond_filestore to generate HTML status pages with links to service graphs that are split up into multiple images, with at most 5 graphs per image. If not specified, only the &quot;disk&quot; status is split up this way.  </dd> 
<dt>--only=test[,test,test]</dt> 
<dd>Save status messages only for the listed set of tests. This can be useful if you have an external script that needs to parse some of the status logs, but you do not want to save all status logs.  </dd> 
<dt>--debug</dt> 
<dd>Enable debugging output.  </dd>
</dl> <h2>FILES</h2>
<p>This module does not rely on any configuration files.</p>
 <h2>SEE ALSO</h2>
<p>xymond_channel(8), xymond_rrd(8), xymond(8), xymon(7)</p>
