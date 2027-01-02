---
title: "xpamb(1)"
name: "xpamb"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xpamb/"
description: "xpamb – the XPA Message Bus"
---

<p>xpamb – the XPA Message Bus</p> <h2>SYNOPSIS</h2>
<p>The xpamb program can act as a "classical" message bus interface between clients and servers. A client can send a data request to the message bus, which then interfaces with multiple servers and returns the data back to the client.</p><h2>OPTIONS</h2>
<p>For xpaset, several optional switches are used to save data and manipulate the stored data:</p>
<ul> <li><b>-data [name]</b> <p>Add the supplied data buffer to a pool of stored data buffers, using the specified name as a unique identifier for later retrieval. An error occurs if the name already exists (use either <b>replace</b> or <b>del</b> to rectify this). The <b>-add</b> switch is supported for backwards compatibility with xpa 2.0.</p> </li> <li><b>-replace [name]</b> <p>Replace previously existing stored data having the same unique name with new data. This essentially is a combination of the <b>del</b> and <b>data</b> commands.</p> </li> <li><b>-info [&quot;'info string'&quot;]</b> <p>When adding a data buffer, you can specify an informational string to be stored with that data. This string will be returned by xpaget:</p>  <pre>  xpaget xpamb foo -info
    </pre> <p>(along with other information such as the date/time of storage and the size of the data buffer) if the -info switch is specified. If the info string contains spaces, you must enclose it in <b>two</b> sets of quotes:</p>  <pre>  cat foo | xpaset xpamb -data foo -info &quot;'this is info on foo'&quot;
    </pre> <p>The first set of quotes is removed by the shell while the second is used to delineate the info string.</p> </li> <li><b>-send [name]</b> <p>Broadcast the stored data buffer to the named template.</p> </li> <li><b>-del [name]</b> <p>Delete the named data buffer and free all allocated space.</p> </li>
</ul>
<p>Switches can be used in any combination that makes sense. For example:</p>

<pre>  cat foo.fits | xpaset xpamb -data foo -info &quot;FITS&quot; &quot;DS9:*&quot; fits foo.fits
</pre>
<p>will broadcast the foo.fits image to all access points of class <b>DS9</b>. In addition, the foo.fits file will be stored under the name of <b>foo</b> for later manipulation such as:</p>

<pre>  xpaset -p xpamb -send foo &quot;DS9:*&quot; fits foo.fits
</pre>
<p>will re-broadcast the foo.fits image to all access points of class &quot;DS9&quot;.</p> <h2>DESCRIPTION</h2>
<p>A &quot;classical&quot; message bus (such as ToolTalk) consists of servers and clients, along with a mediating program that transfers data between different processes. XPA takes a slightly different approach in that communication between clients and servers is direct. This generally is the correct technique when there is only one connection (or even a small number of connections), but can become inefficient for the serving program if a large amount of data is being transferred to many clients. For example, if a real-time data acquisition program is broadcasting a FITS image to several clients, it would need to transmit that image to each client individually. This might interfere with its own processing cycles. The preferable mechanism would be to pass the image off to an intermediate program that can then broadcast the data to the several clients.</p>
<p>The <b>xpamb</b> program can alleviate such problems by functioning as a message bus in cases where such an intermediary process is wanted. It pre-defines a single access point named <b>XPAMB:xpamb</b> to which data can be sent for re-broadcast. You also can tell <b>xpamb</b> to save the data, and associate with that data a new access point, so that it can be retrieved later on.</p>
<p>All interaction with <b>xpamb</b> is performed through <b>xpaset</b> and <b>xpaget</b> (or the corresponding API routines, <b></b><b><i>XPASet()</i></b><b></b> and <b></b><b><i>XPAGet()</i></b><b></b>) to the <b>XPAMB:xpamb</b> access point. That is, <b>xpamb</b> is just another XPA-enabled program that responds to requests from clients. The paramlist is used to specify the targets to which the data will be for re-broadcast, as well as the re-broadcast paramlist:</p>

<pre>  data | xpaset xpamb [switches] broadcast-target broadcast-paramlist
</pre>
<p>Optional switches are used to store data, and manipulate stored data, and are described below.</p>
<p>In its simplest form, you can, for example, send a FITS image to xpamb for broadcasting to all ds9 image simply by executing:</p>

<pre>  cat foo.fits | xpaset xpamb &quot;DS9:*&quot; fits foo.fits
</pre>
<p>Since <b>DS9</b> is the class name for the ds9 image display program, this will result in the FITS image being re-sent to all fits access points for all active image display programs.</p>
<p>You can send stored data and new data to the same set of access points at the same time. The stored data always is sent first, followed by the new data:</p>

<pre>  cat foo2.fits | xpaset xpamb -send foo &quot;DS9:*&quot; fits foo.fits
</pre>
<p>will first send the foo.fits file, and then the foo2.fits file to all access points of class <b>DS9</b>. Notice that in this example, the foo2.fits file is not stored, but it could be stored by using the <b>-store [name]</b> switch on the command line.</p>
<p>The <b>xpaget</b> command can be used to retrieve a data from XPA access points or from a stored data buffer, or retrieve information about a stored data buffer. If no arguments are given:</p>

<pre>  xpaget xpamb
</pre>
<p>then information about all currently stored data buffers is returned. This information includes the data and time at which the data was stored, the size in bytes of the data, and the supplied info string.</p>
<p>If arguments are specified, they will be in the form:</p>

<pre>  xpaget xpamb [-info] [-data] [name [paramlist]]
</pre>
<p>If the optional <b>-info</b> and/or <b>-data</b> switches are specified, then information and/or data will be returned for the named data buffer following the switches. You can use either or both of these switches in a single command. For example, if the -info switch is used:</p>

<pre>  xpaget xpamb -info foo
</pre>
<p>then the info about that stored data buffer will be returned. If the -data is used with a specific name:</p>

<pre>  xpaget xpamb -data foo
</pre>
<p>then the stored data itself will be returned. If both are used:</p>

<pre>  xpaget xpamb -info -data foo
</pre>
<p>then the info will be returned, followed by the data. Note that it is an error to specify one of these switches without a data buffer name and that the paramlist will be ignored.</p>
<p>If neither the <b>-info</b> or <b>-data</b> switch is specified, then the name refers to an XPA access point (with an optional paramlist following). For example:</p>

<pre>  xpaget xpamb ds9 file
</pre>
<p>is equivalent to:</p>

<pre>  xpaget ds9 file
</pre> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>
