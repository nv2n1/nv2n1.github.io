---
title: "image-factory(1)"
name: "image-factory"
section: "1"
letter: "i"
url: "/docs/linux/man/1-image-factory/"
description: "image-factory – build golden Linux images"
---

<p>image-factory – build golden Linux images</p> <h2>SYNOPSIS</h2>
<pre><code>image-factory [-h|--help] [-c|--cache-dir CACHE_DIR] [-f|--format {qcow2,raw}] [--image-size IMAGE_SIZE] [--mac MAC] [--installer-logs] [--no-installer-logs] [--log-file] [--no-log-file] [--log-filename LOG_FILENAME] image</code></pre><h2>DESCRIPTION</h2>
<p><b>image-factory</b> is a command line tool for building golden Linux images. It uses <b>virt-install</b> to do installations via the network. The installation and configuration of the images is done using the netinstall support from the distributions, i.e.</p>
<ul> <li>preseed for Debian/Ubuntu</li> <li>Kickstart for CentOS/Fedora</li> <li>AutoYaST for openSUSE</li>
</ul>
<p><b>image-factory</b> is used by IONOS Cloud to build the golden public Linux images for their Enterprise Cloud. The configuration files are shipped with this project to allow anyone to rebuild their images.</p>
<p><b>image-factory</b> runs following steps:</p>
<ul> <li>Create a virtual RAW image using qemu-img.</li> <li>Cache <b>linux</b> kernel and <b>initrd</b>.</li> <li>Run installation using <b>virt-install</b>. <i>qemu:///session</i> is used as session for normal users and <i>qemu:///system</i> when run as root.</li> <li>The installation partition is mounted and the installer logs are removed.</li> <li><b>zerofree</b> is run on the partition.</li> <li>If <b>format</b> is set to <i>qcow2</i>, the virtual raw images will be converted to qcow2 using <b>qemu-img</b>.</li> <li>The SHA 256 sum is calculated for the image.</li> <li>The image will be uploaded to all locations configured in <b>upload_destinations</b>.</li> <li>If <b>post-build-command</b> is configured, the specified command will be executed.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit</dd> 
<dt><b>-c</b> <i>CACHE_DIR</i>, <b>--cache-dir</b> <i>CACHE_DIR</i></dt> 
<dd>Cache directory (default: <i>~/.cache/image-factory</i> or <i>var/cache/image-factory</i> for root)</dd> 
<dt><b>-f</b> {<i>qcow2</i>,<i>raw</i>}, <b>--format</b> {<i>qcow2</i>,<i>raw</i>}</dt> 
<dd>Image format to use (default: <i>raw</i>)</dd> 
<dt><b>--image-size</b> <i>IMAGE_SIZE</i></dt> 
<dd>Size of the raw image (default: <i>2G</i>)</dd> 
<dt><b>--mac</b> <i>MAC</i></dt> 
<dd>MAC address used in the installation machine</dd> 
<dt><b>--installer-logs</b></dt> 
<dd>Print installer logs into logging output</dd> 
<dt><b>--no-installer-logs</b></dt> 
<dd>Do not print installer logs into logging output</dd> 
<dt><b>--log-file</b></dt> 
<dd>Store logs into a file (in addition to stdout/stderr)</dd> 
<dt><b>--no-log-file</b></dt> 
<dd>Do not store logs into a file (in addition to stdout/stderr)</dd> 
<dt><b>--log-filename</b> <i>LOG_FILENAME</i></dt> 
<dd>log into specified file</dd> 
<dt><i>image</i></dt> 
<dd>Image to build. The date in form of <i>YYYY-MM-DD</i> and the file format suffix will be added to the generated image filename.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Each image needs to be also configured in <i>/etc/image-factory.conf</i> or <i>~/.config/image-factory.conf</i>. These configuration files use the INI file format. The image name will be used as section and following keys are used:</p>
<dl> 
<dt><b>append</b></dt> 
<dd>Extra kernel parameter for the netboot image to use</dd> 
<dt><b>cache_dir</b></dt> 
<dd>Cache directory (default: <i>~/.cache/image-factory</i> or <i>var/cache/image-factory</i> for root). Can be overridden by <b>--cache-dir</b>.</dd> 
<dt><b>cores</b></dt> 
<dd>Number of CPU cores to use during installation. Default: <i>1</i></dd> 
<dt><b>format</b></dt> 
<dd>Image format to use. Can be <i>qcow2</i> or <i>raw</i> (default). Can be overridden by <b>--format</b>.</dd> 
<dt><b>image-size</b></dt> 
<dd>Size of the raw image (default: <i>2G</i>). Can be overridden by <b>--image-size</b>.</dd> 
<dt><b>initrd</b></dt> 
<dd>URI of the netboot installer initrd. Supported schemes are <i>file:</i>, <i>http:</i>, <i>https:</i>, and <i>rsync:</i>. Unless using <i>file:</i>, the specified initrd will be cached locally.</dd> 
<dt><b>installer-logs</b></dt> 
<dd>Boolean whether to print installer logs into logging output. Can be overridden by <b>--installer-logs</b> or <b>--no-installer-logs</b>.</dd> 
<dt><b>keep-raw</b></dt> 
<dd>Boolean whether to keep raw image (in case format is not raw). Default is <i>False</i>.</dd> 
<dt><b>kickstart</b></dt> 
<dd>Filename of the Kickstart file. Needed when using Kickstart on CentOS/Fedora.</dd> 
<dt><b>linux</b></dt> 
<dd>URI of the netboot installer Linux kernel. Supported schemes are <i>file:</i>, <i>http:</i>, <i>https:</i>, and <i>rsync:</i>. Unless using <i>file:</i>, the specified kernel will be cached locally.</dd> 
<dt><b>log-file</b></dt> 
<dd>Boolean whether to store logs into a file (in addition to stdout/stderr). Can be overridden by <b>--log-file</b> or <b>--no-log-file</b>.</dd> 
<dt><b>log-filename</b></dt> 
<dd>Filename to log into (if enabled). Can be overridden by <b>--log-filename</b>.</dd> 
<dt><b>mac</b></dt> 
<dd>MAC address used in the installation machine. Can be overridden by <b>--mac</b>.</dd> 
<dt><b>post-build-command</b></dt> 
<dd>Optional command to run after the image was successfully built. The name of the image will be passed as first argument.</dd> 
<dt><b>preseed</b></dt> 
<dd>Filename of the preseed file. Needed when using preseed on Debian/Ubuntu.</dd> 
<dt><b>ram</b></dt> 
<dd>Memory for virtual machine to use during installation.</dd> 
<dt><b>upload_destinations</b></dt> 
<dd>Comma-separated list of upload destinations. Each upload destination needs a section in the configuration file (see UPLOAD DESTINATION CONFIGURATION below). To disable the upload, let <b>upload_destinations</b> undefined or set to an empty string.</dd> 
<dt><b>vnc</b></dt> 
<dd>VNC port for the installation virtual machine. It is recommended to bind the VNC port to localhost only.</dd> 
<dt><b>yast</b></dt> 
<dd>Filename of the AutoYaST file. Needed when using AutoYaST on openSUSE.</dd>
</dl> <h2>UPLOAD DESTINATION CONFIGURATION</h2>
<p>Each upload destination configured in <b>upload_destinations</b> needs a section in the INI configuration, where at least <b>upload_type</b> and <b>upload_target</b> are set. Following keys are accepted:</p>
<dl> 
<dt><b>post-upload-command</b></dt> 
<dd>Additional command to run after a successful upload. <i>${image}</i> can be used as parameter in post-upload-command. If multiple commands are needed, suffix the key with a number (counting up from 1), e.g. <b>post-upload-command1</b>.</dd> 
<dt><b>upload_args</b></dt> 
<dd>Additional arguments for the upload command to use, e.g. <i>--progress</i> for uploads with rsync.</dd> 
<dt><b>upload_target</b></dt> 
<dd>Upload target in the format the upload type supports it.</dd> 
<dt><b>upload_type</b></dt> 
<dd>Type of upload. Currently only <i>rsync</i> is supported.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-qemu-img/">qemu-img</a>(1), <a href="/docs/linux/man/1-virt-install/">virt-install</a>(1), <a href="/docs/linux/man/8-zerofree/">zerofree</a>(8)</p> <h2>AUTHOR</h2>
<p>Benjamin Drung <a href="mailto:benjamin.drung@ionos.com">benjamin.drung@ionos.com</a></p>
