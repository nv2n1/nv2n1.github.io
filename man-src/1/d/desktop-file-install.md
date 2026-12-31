---

title: "desktop-file-install(1)"
name: "desktop-file-install"
section: "1"
letter: "d"
url: "/docs/linux/man/1-desktop-file-install/"
description: "desktop-file-install, desktop-file-edit – Installation and edition of desktop files"
---

<p>desktop-file-install, desktop-file-edit – Installation and edition of desktop files</p> <h2>SYNOPSIS</h2>
<p>desktop-file-install [--dir=DIR] [-m MODE|--mode=MODE] [--vendor=VENDOR] [--delete-original] [--rebuild-mime-info-cache] [EDITOPTION]... FILE...</p><p>desktop-file-edit [EDITOPTION]... FILE</p><h2>DESCRIPTION</h2>
<p>The <i>desktop-file-install</i> program is a tool to install, and optionally edit, desktop files. The <i>desktop-file-edit</i> program is a tool to edit a desktop file. They are mostly useful for developers and packagers.</p>
<p>Various options are available to edit the desktop files. The edit options can be specified more than once and will be processed in the same order as the options passed to the program.</p>
<p><i>desktop-file-install</i> and <i>desktop-file-edit</i> will always try to validate the resulting desktop file. A failure to validate might lead to the abortion of the installation of the desktop files.</p>
<p>The list of registered categories and desktop environments is defined in the Menu specification: <i>http://freedesktop.org/wiki/Specifications/menu-spec</i>.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><i>--dir=DIR</i></dt> 
<dd>Install desktop files to the <i>DIR</i> directory.</dd> 
<dt><i>-m, --mode=MODE</i></dt> 
<dd>Set the permissions of the destination files to <i>MODE</i>.</dd> 
<dt><i>--vendor=VENDOR</i></dt> 
<dd>Add a vendor prefix to the desktop files. If a file already has this prefix, nothing happens; else, the file will be named <i>VENDOR</i>-<i>FILE</i>. For example: if <i>VENDOR</i> is <b>freedesktop.org</b> and <i>FILE</i> is <b>specification.desktop</b>, the result file will be <b>freedesktop.org-specification.desktop</b>.</dd> 
<dt><i>--delete-original</i></dt> 
<dd>Delete the source desktop files, leaving only the target files. Effectively &quot;renames&quot; the desktop files.</dd> 
<dt><i>--rebuild-mime-info-cache</i></dt> 
<dd>Rebuild the MIME types application database after installing the desktop files. See <i><a href="/docs/linux/man/1-update-desktop-database/">update-desktop-database</a>(1)</i> for information about this database.</dd>
</dl> <h2>EDIT OPTIONS</h2>
<p>The following edit options are supported:</p>
<dl> 
<dt><i>--set-key=KEY</i></dt> 
<dd>Set the KEY key to the value passed to the next <i>--set-value</i> option. A matching <i>--set-value</i> option is mandatory.</dd> 
<dt><i>--set-value=VALUE</i></dt> 
<dd>Set the key specified with the previous <i>--set-key</i> option to VALUE. A matching <i>--set-key</i> option is mandatory.</dd> 
<dt><i>--set-name=NAME</i></dt> 
<dd>Set the name (key <b>Name</b>) to NAME. If a name was already set, it will be overridden. Localizations of the old name will be removed.</dd> 
<dt><i>--copy-name-to-generic-name</i></dt> 
<dd>Copy the value of the <b>Name</b> key to the <b>GenericName</b> key. Note that a desktop file requires a <b>Name</b> key to be valid, so this option will always have an effect.</dd> 
<dt><i>--set-generic-name=GENERIC-NAME</i></dt> 
<dd>Set the generic name (key <b>GenericName</b>) to GENERIC-NAME. If a generic name was already set, it will be overridden. Localizations of the old generic name will be removed.</dd> 
<dt><i>--copy-generic-name-to-name</i></dt> 
<dd>Copy the value of the <b>GenericName</b> key to the <b>Name</b> key, if the <b>GenericName</b> key is present.</dd> 
<dt><i>--set-comment=COMMENT</i></dt> 
<dd>Set the comment (key <b>Comment</b>) to COMMENT. If a comment was already set, it will be overridden. Localizations of the old comment will be removed.</dd> 
<dt><i>--set-icon=ICON</i></dt> 
<dd>Set the icon (key <b>Icon</b>) to ICON. If an icon was already set, it will be overridden. Localizations of the old icon will be removed.</dd> 
<dt><i>--add-category=CATEGORY</i></dt> 
<dd>Add <i>CATEGORY</i> to the list of categories (key <b>Categories</b>). If <i>CATEGORY</i> was already present in the list, this operation is a no-op. A non-registered category should be prefixed with <b>X-</b>.</dd> 
<dt><i>--remove-category=CATEGORY</i></dt> 
<dd>Remove <i>CATEGORY</i> from the list of categories (key <b>Categories</b>). If <i>CATEGORY</i> was not present in the list, this operation is a no-op.</dd> 
<dt><i>--add-mime-type=MIME-TYPE</i></dt> 
<dd>Add <i>MIME-TYPE</i> to the list of MIME types (key <b>MimeType</b>). If <i>MIME-TYPE</i> was already present in the list, this operation is a no-op.</dd> 
<dt><i>--remove-mime-type=MIME-TYPE</i></dt> 
<dd>Remove <i>MIME-TYPE</i> from the list of MIME types (key <b>MimeType</b>). If <i>MIME-TYPE</i> was not present in the list, this operation is a no-op.</dd> 
<dt><i>--add-only-show-in=ENVIRONMENT</i></dt> 
<dd>Add <i>ENVIRONMENT</i> to the list of desktop environments where the desktop files should be displayed (key <b>OnlyShowIn</b>). If <i>ENVIRONMENT</i> was already present in the list, this operation is a no-op. A non-registered desktop environment should be prefixed with <b>X-</b>. Note that an empty <b>OnlyShowIn</b> key in a desktop file means that the desktop file will be displayed in all environments.</dd> 
<dt><i>--remove-only-show-in=ENVIRONMENT</i></dt> 
<dd>Remove <i>ENVIRONMENT</i> from the list of desktop environments where the desktop files should be displayed (key <b>OnlyShowIn</b>). If <i>ENVIRONMENT</i> was not present in the list, this operation is a no-op.</dd> 
<dt><i>--add-not-show-in=ENVIRONMENT</i></dt> 
<dd>Add <i>ENVIRONMENT</i> to the list of desktop environments where the desktop files should not be displayed (key <b>NotShowIn</b>). If <i>ENVIRONMENT</i> was already present in the list, this operation is a no-op. A non-registered desktop environment should be prefixed with <b>X-</b>. Note that an empty <b>NotShowIn</b> key in a desktop file means that the desktop file will be displayed in all environments.</dd> 
<dt><i>--remove-not-show-in=ENVIRONMENT</i></dt> 
<dd>Remove <i>ENVIRONMENT</i> from the list of desktop environments where the desktop files should not be displayed (key <b>NotShowIn</b>). If <i>ENVIRONMENT</i> was not present in the list, this operation is a no-op.</dd> 
<dt><i>--remove-key=KEY</i></dt> 
<dd>Remove the <i>KEY</i> key from the desktop files, if present.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Some environment variables change the behavior of <i>desktop-file-install</i>:</p>
<p><b>DESKTOP_FILE_VENDOR</b></p>
<dl> 
 
<dd>This variable can be used as an alternative to the <i>--vendor</i> option. If the <i>--vendor</i> option is used, this environment variable will be ignored.</dd>
</dl>
<p><b>DESKTOP_FILE_INSTALL_DIR</b></p>
<dl> 
 
<dd>This variable can be used as an alternative to the <i>--dir</i> option. If the <i>--dir</i> option is used, this environment variable will be ignored.</dd>
</dl>
<p><b>RPM_BUILD_ROOT</b></p>
<dl> 
 
<dd>This variable is set when building RPM packages. If the <i>--dir</i> option and the <b>DESKTOP_FILE_INSTALL_DIR</b> environment variable are not used, it will automatically be prepended to the default install directory to install the desktop files appropriately when building packages.</dd>
</dl> <h2>BUGS</h2>
<p>If you find bugs in the <i>desktop-file-install</i> program, please report these on https://bugs.freedesktop.org.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-desktop-file-validate/">desktop-file-validate</a>(1)</b> <b><a href="/docs/linux/man/1-update-desktop-database/">update-desktop-database</a>(1)</b></p>
