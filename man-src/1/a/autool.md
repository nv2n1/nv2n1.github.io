---
title: "autool(1)"
name: "autool"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autool/"
description: "autool – audio play/record tool compatible with audiotool"
---

<p>autool – audio play/record tool compatible with <i>audiotool</i></p> <h2>SYNOPSYS</h2>
<p><b>audiotool</b> [-audio <i>servername</i>] [-volume <i>percent</i>] [-display <i>displayname</i>] [-geom geometry<i>] </i><i>filename</i><i></i></p> <h2>DESCRIPTION</h2>
<p>The <i>autool</i> program is a replacement for the Sun <i>audiotool</i> program used to send audio files to Network Audio System servers. It can be used either by making a symbolic link name <i>audiotool</i> that points to <i>autool</i> and is before the OpenWindows version or by changing the OpenWindows deskset bindings database with the <i>binder(1)</i> command.</p> <h2>OPTIONS</h2>
<p>The following options may be used with the <i>autool</i> program:</p>
<dl> 
<dt><b>-audio </b><i>servername</i></dt> 
<dd>This option specifies the Network Audio System server on which the files should be played.</dd> 
<dt><b>-volume </b><i>0-100</i></dt> 
<dd>This option specifies the volume at which the data should be played as a percentage of the maximum possible volume. The default is 10 percent.</dd> 
<dt><b>-display </b><i>displayname</i></dt> 
<dd>This option specifies the X Window System on which the control panel should be displayed.</dd> 
<dt><b>-geom </b><i>geometry</i></dt> 
<dd>This option specifies the position and size of the control panel.</dd>
</dl> <h2>CONFIGURING OPENWINDOWS TO USE AUTOOL</h2>
<p>OpenWindows users can configure deskset applications to use <i>autool</i> to play audio files through following steps:</p>
<dl> 
<dt>1.</dt> 
<dd>Run the deskset configuration program <i>binder</i>.</dd> 
<dt>2.</dt> 
<dd>Locate the entry in the scrolling list named <b>audio-file</b> click on it once with the left mouse button.</dd> 
<dt>3.</dt> 
<dd>From the <b>Props</b> menu, select the <b>Icon...</b> entry with the right mouse button.</dd> 
<dt>4.</dt> 
<dd>Click on the button marked <b>(+)</b> in the lower right corner with the left mouse button. This will expand the window, adding another panel to the right.</dd> 
<dt>5.</dt> 
<dd>On the line marked <b>Application</b> in the panel on the right, change ``audiotool'' to ``autool'' (you will need to specify a full path name if you have not installed <i>autool</i> in a directory in your path). The initial volume (which is a percentage relative to the recorded level; the default is 10) can be increased by inserting the ``-v <i>percent</i>'' option between ``autool'' and ``$FILE''.</dd> 
<dt>6.</dt> 
<dd>Press the <i>Apply</i> button in the left panel.</dd> 
<dt>7.</dt> 
<dd>Back in the main <i>binder</i> window, press the <i>Save</i> button in the upper left corner.</dd> 
<dt>8.</dt> 
<dd>Restart any deskset applications such as <i>filemgr</i> to have the updated values take effect.</dd>
</dl>
<p>Double clicking in <i>filemgr</i> on file names that end in <b>.snd</b> will now cause <i>autool</i> to invoked.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables are used by <i>autool</i>:</p>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This variable specifies the default audio server to contact if <i>-audio</i> is not specified on the command line.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>If <b>AUDIOSERVER</b> is not set, this variable is examined to find the name of the corresponding X Window System display.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Dave Lemke, Network Computing Devices, Inc.</p>
