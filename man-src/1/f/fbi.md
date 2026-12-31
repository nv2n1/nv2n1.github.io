---

title: "fbi(1)"
name: "fbi"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbi/"
description: "fbi – Linux framebuffer imageviewer"
---

<p>fbi – Linux framebuffer imageviewer</p> <h2>SYNOPSIS</h2>
<pre><code>fbi [options] file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Fbi</b> displays the specified file(s) on the linux console using the framebuffer device. <i>PhotoCD</i>, <i>jpeg</i>, <i>ppm</i>, <i>gif</i>, <i>tiff</i>, <i>xpm</i>, <i>xwd</i>, <i>bmp</i>, <i>png</i> and <i>webp</i> formats are supported natively. For other <b>fbi</b> tries to use <b><a href="/docs/linux/man/1-imagemagick/">ImageMagick</a></b>(1)'s <b><a href="/docs/linux/man/1-convert/">convert</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage info.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print <b>fbi</b> version number.</dd> 
<dt><b>--store</b></dt> 
<dd>Write command line arguments to config file <i>~/.fbirc</i>.</dd> 
<dt><b>-l</b><i> file</i><b>, --list</b><i> file</i></dt> 
<dd>Read image filelist from <i>file</i>.</dd> 
<dt><b>-P, --text</b></dt> 
<dd>Enable textreading mode. In this mode <b>fbi</b> will display large images without vertical offset (default is to center the images). The <b>SPACE</b> command will first try to scroll down and go to the next image only if it is already on the bottom of the page. Useful if the images you are watching are text pages, all you have to do to get the next piece of text is to press space...</dd> 
<dt><b>-a, --autozoom</b></dt> 
<dd>Enable autozoom. <b>Fbi</b> will automagically pick a reasonable zoom factor when loading a new image.</dd> 
<dt><b>--(no)autoup</b></dt> 
<dd>Like autozoom, but scale up only.</dd> 
<dt><b>--(no)autodown</b></dt> 
<dd>Like autozoom, but scale down only.</dd> 
<dt><b>--(no)fitwidth</b></dt> 
<dd>Use width only for autoscaling.</dd> 
<dt><b>-v, --(no)verbose</b></dt> 
<dd>Be verbose: enable status line on the bottom of the screen (enabled by default).</dd> 
<dt><b>-u, --(no)random</b></dt> 
<dd>Randomize the order of the filenames.</dd> 
<dt><b>--(no)comments</b></dt> 
<dd>Display comment tags (if present) instead of the filename. Probably only useful if you added reasonable comments yourself (using <b><a href="/docs/linux/man/1-wrjpgcom/">wrjpgcom</a></b>(1) for example), otherwise you likely just find texts pointing to the software which created the image.</dd> 
<dt><b>-e, --(no)edit</b></dt> 
<dd>Enable editing commands.</dd> 
<dt><b>--(no)backup</b></dt> 
<dd>Create backup files (when editing images).</dd> 
<dt><b>-p, --(no)preserve</b></dt> 
<dd>Preserve timestamps (when editing images).</dd> 
<dt><b>--(no)readahead</b></dt> 
<dd>Read ahead images into cache.</dd> 
<dt><b>--cachemem</b><i> size</i></dt> 
<dd>Image cache <i>size</i> in megabytes (default is 256).</dd> 
<dt><b>--blend</b><i> time</i></dt> 
<dd>Image blend <i>time</i> in milliseconds.</dd> 
<dt><b>-T</b><i> n</i><b>, --vt</b><i> n</i></dt> 
<dd>Start on virtual console <i>n</i>.</dd> 
<dt><b>-s</b><i> steps</i><b>, --scroll</b><i> steps</i></dt> 
<dd>Set scroll <i>steps</i> in pixels (default is 50).</dd> 
<dt><b>-t</b><i> sec</i><b>, --timeout</b><i> sec</i></dt> 
<dd>Start a continuous slideshow where each image is loaded at <i>sec</i> second intervals without any keypress.</dd> 
<dt><b>-1, --(no)once</b></dt> 
<dd>Don't loop (only use with <b>-t</b>).</dd> 
<dt><b>-r</b><i> n</i><b>, --resolution</b><i> n</i></dt> 
<dd>Select resolution, <i>n = 1..5</i> (default is 3, only <i>PhotoCD</i>).</dd> 
<dt><b>-g</b><i> n</i><b>, --gamma</b><i> n</i></dt> 
<dd>Gamma correction. Requires <i>Pseudocolor</i> or <i>Directcolor</i> visual, doesn't work for <i>Truecolor</i> (default is 1).</dd> 
<dt><b>-f</b><i> &lt;arg&gt;</i><b>, --font</b><i> &lt;arg&gt;</i></dt> 
<dd>Set font. This <i>&lt;arg&gt;</i> can be anything fontconfig accepts (see <b><a href="/docs/linux/man/5-fonts-conf/">fonts-conf</a></b>(5)). Try <b><a href="/docs/linux/man/1-fc-list/">fc-list</a></b>(1) for a list of known fonts on your system. The fontconfig config file is evaluated as well, so any generic stuff defined there (such as mono, sans) will work as well. It is recommended to use monospaced fonts, the textboxes (help text, exif info) look better then.</dd> 
<dt><b>-d</b><i> /dev/fbN</i><b>, --device</b><i> /dev/fbN</i></dt> 
<dd>Use <i>/dev/fbN</i> device framebuffer. Default is the one your virtual console is mapped to.</dd> 
<dt><b>-m</b><i> videomode</i><b>, --mode</b><i> videomode</i></dt> 
<dd>Name of the video mode to use (video mode must be listed in <i>/etc/fb.modes</i>). Default is not to change the video mode.</dd> 
<dt><b>--(no)interactive</b></dt> 
<dd>Allow interactively controlling the program from the keyboard. This requires that <i>stdin</i> is a TTY. Default is to allow interactive control.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>Fbi</b> uses the following environment variables:</p>
<dl> 
<dt><b>FBGAMMA</b></dt> 
<dd>This variable may be used to specify a default gamma correction.</dd>
</dl> <h2>COMMAND USAGE</h2>
<p>The commands take effect immediately; it is not necessary to type a carriage return.</p>
<p>In the following commands, <i>i</i> is a numerical argument.</p> <h3>Scrolling</h3>
<dl> 
<dt><b>LEFT_ARROW</b>, <b>RIGHT_ARROW</b>, <b>UP_ARROW</b>, <b>DOWN_ARROW</b></dt> 
<dd>Scroll large images.</dd> 
<dt><b>PREV_SCREEN</b>, <b>k</b></dt> 
<dd>Previous image.</dd> 
<dt><b>NEXT_SCREEN</b>, <b>SPACE</b>, <b>j</b></dt> 
<dd>Next image.</dd> 
<dt><i>i</i><b>g</b></dt> 
<dd>Jump to image #<i>i</i>.</dd> 
<dt><b>RETURN</b></dt> 
<dd>Write the filename of the current image to <b><a href="/docs/linux/man/3-stdout/">stdout</a></b>(3), then go to the next image.</dd>
</dl>
<p>The <b>RETURN</b> vs. <b>SPACE</b> key thing can be used to create a file list while reviewing the images and use the list for batch processing later on:</p>
<p> <br/> <i>fbi file1.gif file2.jpg file3.jpg &gt; fileimagelist.lst</i> <br/>
</p>
<p> <br/> some <b>RETURN</b> and <b>SPACE</b>...</p>
<p> <br/> <i>fbi -l fileimagelist.lst</i> <br/>
</p> <h3>Zoom</h3>
<dl> 
<dt><b>a</b></dt> 
<dd>Autozoom.</dd> 
<dt><b>+</b></dt> 
<dd>In.</dd> 
<dt><b>-</b></dt> 
<dd>Out.</dd> 
<dt><i>i</i><b>s</b></dt> 
<dd>Set zoom to <i>i</i>%.</dd>
</dl> <h3>Other</h3>
<dl> 
<dt><b>ESQ</b>, <b>q</b></dt> 
<dd>Quit.</dd> 
<dt><b>v</b></dt> 
<dd>Toggle status line.</dd> 
<dt><b>h</b></dt> 
<dd>Display textbox with brief help.</dd> 
<dt><b>i</b></dt> 
<dd>Display textbox with some <i>EXIF</i> info.</dd> 
<dt><b>p</b></dt> 
<dd>Pause the slideshow (if started with <b>-t</b>, toggle).</dd>
</dl> <h3>Edit mode</h3>
<p><b>Fbi</b> also provides some very basic image editing facilities. You have to start <b>fbi</b> with the <i>-e</i> switch to use them.</p>
<dl> 
<dt><b>D</b>, <b>Shift+d</b></dt> 
<dd>Delete image.</dd> 
<dt><b>r</b></dt> 
<dd>Rotate 90 degrees clockwise.</dd> 
<dt><b>l</b></dt> 
<dd>Rotate 90 degrees counter-clock wise.</dd> 
<dt><b>x</b></dt> 
<dd>Mirror image vertically (top / bottom).</dd> 
<dt><b>y</b></dt> 
<dd>Mirror image horizontally (left to right).</dd>
</dl>
<p>The delete function actually wants a capital letter <b>D</b>, thus you have to type <b>Shift+d</b>. This is done to avoid deleting images by mistake because there are no safety bells: If you ask <b>fbi</b> to delete the image, it will be deleted without questions asked.</p>
<p>The rotate function actually works for <i>JPEG</i> images only. It does a lossless transformation of the image.</p> <h2>BUGS</h2>
<p><b>Fbi</b> needs rw access to the framebuffer devices (<i>/dev/fbN</i>), i.e you (our your admin) have to make sure <b>fbi</b> can open the devices in rw mode. The IMHO most elegant way is to use <b><a href="/docs/linux/man/7-pam/">PAM</a></b>(7) to chown the devices to the user logged in on the console. Another way is to create some group, chown the special files to that group and put the users which are allowed to use the framebuffer device into the group. You can also make the special files world writable, but be aware of the security implications this has. On a private box it might be fine to handle it this way though.</p>
<p><b>Fbi</b> also needs access to the linux console (<i>/dev/ttyN</i>) for sane console switch handling. That is obviously no problem for console logins, but any kind of a pseudo tty (xterm, ssh, screen, ...) will <b>not</b> work.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-convert/">convert</a></b>(1), <b>fbset</b>(1), <b><a href="/docs/linux/man/1-fc-list/">fc-list</a></b>(1), <b><a href="/docs/linux/man/1-imagemagick/">imagemagick</a></b>(1), <b><a href="/docs/linux/man/1-wrjpgcom/">wrjpgcom</a></b>(1), <b><a href="/docs/linux/man/5-fonts-conf/">fonts-conf</a></b>(5), <b><a href="/docs/linux/man/7-pam/">PAM</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Gerd Hoffmann <b>&lt;gerd@kraxel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2012 Gerd Hoffmann &lt;gerd@kraxel.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
