---
title: "rofi-thumbnails(5)"
name: "rofi-thumbnails"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rofi-thumbnails/"
description: "rofi-thumbnails – Rofi thumbnails system"
---

<p><b>rofi-thumbnails</b> - Rofi thumbnails system</p> <h2>DESCRIPTION</h2>
<p><b>rofi</b> is now able to show thumbnails for all file types where an XDG compatible thumbnailer is present in the system.</p>
<p>This is done by default in filebrowser and recursivebrowser mode, if <b>rofi</b> is launched with the <b>-show-icons</b> argument.</p>
<p>In a custom user script or dmenu mode, it is possible to produce entry icons using XDG thumbnailers by adding the prefix <b>thumbnail://</b> to the filename specified after <b>\0icon\x1f</b>, for example:</p>
<dl> 
 
<dd> <pre>echo -en &quot;EntryName\0icon\x1fthumbnail://path/to/file\n&quot; | rofi -dmenu -show-icons
    </pre> </dd>
</dl> <h3>XDG thumbnailers</h3>
<p>XDG thumbnailers are files with a “.thumbnailer” suffix and a structure similar to “.desktop” files for launching applications. They are placed in <b>/usr/share/thumbnailers/</b> or <b>$HOME/.local/share/thumbnailers/</b>, and contain a list of mimetypes, for which is possible to produce the thumbnail image, and a string with the command to create said image. The example below shows the content of <b>librsvg.thumbnailer</b>, a thumbnailer for svg files using librsvg:</p>
<dl> 
 
<dd> <pre>[Thumbnailer Entry]
TryExec=/usr/bin/gdk-pixbuf-thumbnailer
Exec=/usr/bin/gdk-pixbuf-thumbnailer -s %s %u %o
MimeType=image/svg+xml;image/svg+xml-compressed;
    </pre> </dd>
</dl>
<p>The images produced are named as the md5sum of the input files and placed, depending on their size, in the XDG thumbnails directories: <b>$HOME/.cache/thumbnails/{normal,large,x-large,xx-large}</b>. They are then loaded by <b>rofi</b> as entry icons and can also be used by file managers like Thunar, Caja or KDE Dolphin to show their thumbnails. Additionally, if a thumbnail for a file is found in the thumbnails directories (produced previously by <b>rofi</b> or a file manager), <b>rofi</b> will load it instead of calling the thumbnailer.</p>
<p>If a suitable thumbnailer for a given file is not found, <b>rofi</b> will try to use the corresponding mimetype icon from the icon theme.</p> <h3>Custom command to create thumbnails</h3>
<p>It is possible to use a custom command to generate thumbnails for generic entry names, for example a script that downloads an icon given its url or selects different icons depending on the input. This can be done providing the <b>-preview-cmd</b> argument followed by a string with the command to execute, with the following syntax:</p>
<dl> 
 
<dd> <pre>rofi ... -preview-cmd 'path/to/script_or_cmd &quot;{input}&quot; &quot;{output}&quot; &quot;{size}&quot;'
    </pre> </dd>
</dl>
<p><b>rofi</b> will call the script or command substituting <b>{input}</b> with the input entry icon name (the string after <b>\0icon\x1fthumbnail://</b>), <b>{output}</b> with the output filename of the thumbnail and <b>{size}</b> with the requested thumbnail size. The script or command is responsible of producing a thumbnail image (if possible respecting the requested size) and saving it in the given <b>{output}</b> filename.</p> <h3>Issues with AppArmor</h3>
<p>In Linux distributions using AppArmor (such as Ubuntu and Debian), the default rules shipped can cause issues with thumbnails generation. If that is the case, AppArmor can be disabled by issuing the following commands</p>
<dl> 
 
<dd> <pre>sudo systemctl stop apparmor
sudo systemctl disable apparmor
    </pre> </dd>
</dl>
<p>In alternative, the following apparmor profile con be placed in a file named /etc/apparmor.d/usr.bin.rofi</p>
<dl> 
 
<dd> <pre>#vim:syntax=apparmor
# AppArmor policy for rofi
#include &lt;tunables/global&gt;
/usr/bin/rofi {
    #include &lt;abstractions/base&gt;
    # TCP/UDP network access for NFS
    network inet  stream,
    network inet6 stream,
    network inet  dgram,
    network inet6 dgram,
    /usr/bin/rofi mr,
    @{HOME}/ r,
    @{HOME}/** rw,
    owner @{HOME}/.cache/thumbnails/** rw,
}
    </pre> </dd>
</dl>
<p>then run</p>
<dl> 
 
<dd> <pre>apparmor_parser  -r /etc/apparmor.d/usr.bin.rofi
    </pre> </dd>
</dl>
<p>to reload the rule. This assumes that <b>rofi</b> binary is in /usr/bin, that is the case of a standard package installation.</p>
