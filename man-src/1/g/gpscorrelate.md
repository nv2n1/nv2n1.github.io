---

title: "gpscorrelate(1)"
name: "gpscorrelate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpscorrelate/"
description: "gpscorrelate – correlates digital images with GPS data filling EXIF fields"
---

<p> gpscorrelate &#8211; correlates digital images with GPS data filling EXIF fields </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>gpscorrelate</code> [-z | --timeadd&nbsp;+/-<i>HH</i>[:<i>MM</i>]] [-O | --photooffset&nbsp;<i>seconds</i>] [-i | --no-interpolation] [-v | --verbose] [-d | --datum&nbsp;<i>datum</i>] [-n | --no-write] [-m | --max-dist&nbsp;<i>time</i>] [-t | --ignore-tracksegs] [-M | --no-mtime] [-f | --fix-timestamps] [-p | --degmins] -g&nbsp;<i>file.gpx</i> <i>image.jpg</i>&#8230;</dt>
<dt> <code>gpscorrelate</code> -s | --show | -o | --machine <i>image.jpg</i>&#8230;</dt>
<dt> <code>gpscorrelate</code> [-M | --no-mtime] {-r | --remove} <i>image.jpg</i>&#8230;</dt>
<dt> <code>gpscorrelate</code> -V | --version | -h | --help</dt>
<dt> <code>gpscorrelate-gui</code></dt></dl>
<h2>DESCRIPTION</h2>
<dd>This manual page documents briefly the <code>gpscorrelate</code> and <code>gpscorrelate-gui</code> commands. </dd>
<p> There is an extended documenation available in HTML format; see below. </p>
<p> <code>gpscorrelate</code> is a program that acts on digital images in JPEG format filling EXIF (Exchangeable Image File Format) fields related to GPS (Global Positioning System) information. Source for the GPS data is a record of GPS information encoded in GPX (GPS Exchange Format) Format. The act of filling those fields is referred to as <i>correlation</i>. </p>
<p> If GPS data are available at the precise moment the image was taken (with a 1-second granularity) the GPS data are stored unmodified in EXIF fields. If they are not linear interpolation of GPS data available at moments before and after the image was taken can be used. </p>
<p> <code>gpscorrelate</code> is a command line tool implementing correlation whereas <code>gpscorrelate-gui</code> is the corresponding GTK+ graphical user interface.</p>
<h2>OPTIONS</h2>
<p> These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-&#8216;). A summary of options is included below. For a complete description, see the HTML documentation. </p>
<p> <code>-g</code>, <code>--gps</code> <i>file.gpx</i></p>
<dl>
<dd> correlate using the specified GPX file with GPS data</dd></dl>
<p> <code>-s</code>, <code>--show</code></p>
<dl>
<dd> only show the GPS data of the given images</dd></dl>
<p> <code>-o</code>, <code>--machine</code></p>
<dl>
<dd> only show the GPS data of the given images in a machine readable output, if there is any</dd></dl>
<p> <code>-r</code>, <code>--remove</code></p>
<dl>
<dd> only remove GPS EXIF data from the given images</dd></dl>
<p> <code>-z</code>, <code>--timeadd</code> <code>+/-</code><i>XX</i>[<code>:</code><i>XX</i>]</p>
<dl>
<dd> time to add to GPS data to make it match the timestamps of the images. GPS data is in UTC; images are not likely to be in UTC. Enter the timezone used when taking the images: eg, <code>+8</code> for Perth</dd></dl>
<p> <code>-O</code>, <code>--photooffset</code> <i>seconds</i></p>
<dl>
<dd> time in seconds to add to the photo timestamp to make it match the GPS timestamp. To determine the amount of seconds needed, just create a picture of your GPS device showing the current time and compare it with the timestamp of your photo file.</dd></dl>
<p> <code>-i</code>, <code>--no-interpolation</code></p>
<dl>
<dd> disable interpolation between points. Interpolation is linear, points are rounded if disabled</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> show which GPS data has been selected for each image</dd></dl>
<p> <code>-d</code>, <code>--datum</code> <i>datum</i></p>
<dl>
<dd> specify measurement datum. If not set, WGS-84 used</dd></dl>
<p> <code>-n</code>, <code>--no-write</code></p>
<dl>
<dd> do not write the exif data. Useful with <code>--verbose</code></dd></dl>
<p> <code>-m</code>, <code>--max-dist</code> <i>time</i></p>
<dl>
<dd> max time outside points that image will be matched. Time is in seconds</dd></dl>
<p> <code>-t</code>, <code>--ignore-tracksegs</code></p>
<dl>
<dd> Interpolate between track segments, too</dd></dl>
<p> <code>-M</code>, <code>--no-mtime</code></p>
<dl>
<dd> Do not change mtime of modified files</dd></dl>
<p> <code>-f</code>, <code>--fix-timestamps</code></p>
<dl>
<dd> Fix broken GPS datestamps written with versions &lt; 1.5.2</dd></dl>
<p> <code>-p</code>, <code>--degmins</code></p>
<dl>
<dd> Write location as DD MM.MM as was default before &lt; 1.5.3</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Only show summary of options</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Only print the version</dd></dl>
<h2>SEE ALSO</h2>
<p> gpsd (1), gpsbabel (1), gpxlogger (1), cgpxlogger (1). </p>
<p> The documentation of gpscorrelate and gpscorrelate-gui in HTML format are available on the filesystem at /usr/share/doc/gpscorrelate-1.6.0.</p>
<h2>AUTHOR</h2>
<p> This manual page was initially written by Stefano Zacchiroli zack [at] debian.org for the Debian(TM) system. It was extended by Till Maas opensource [at] till.name. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation. </p>
<p> On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
<h2>AUTHOR</h2>
<p> <code>Stefano Zacchiroli</code></p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2006, 2008 Stefano Zacchiroli zack [at] debian.org, Till Maas </p>
