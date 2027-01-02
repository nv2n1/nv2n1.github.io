---
title: "fcopy(8)"
name: "fcopy"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fcopy/"
description: "fcopy – copy files using classes"
---

<p>fcopy – copy files using classes</p> <h2>SYNOPSIS</h2>
<pre><code>fcopy [options] SOURCE...</code></pre><h2>DESCRIPTION</h2>
<p>Copy a file from SOURCE to its target using classes. It also sets permission modes for owner and group. Each SOURCE argument is a directory which contains one or more template files for the source file to copy. Depending on the list of defined classes, one file of the source directory is selected and copied to the target. The target filename is the name of the source directory.</p>
<p>The exit code returned by fcopy is 0 if all files are copied successfully and &gt;0 if an error occurs. For every successfully copied file, a log message is printed to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Options -c, -s, -t and a SOURCE are required. Usually -c, -s and -t</dt> 
<dd>are set via variables in FAI.</dd> 
<dt><b>-B</b></dt> 
<dd>Remove backup files with suffix .pre_fcopy. You can also set the environment variable FCOPY_NOBACKUP to 1.</dd> 
<dt><b>-b </b><i>dir</i></dt> 
<dd>Don't copy files to file.pre_fcopy, but use hierarchy under &quot;dir&quot; instead. The same effect is achieved by setting environment variable FAI_BACKUPDIR.</dd> 
<dt><b>-c </b><i>class[,class]</i></dt> 
<dd>Define classes. Multiple classes must be comma separated. If not specified, use the shell environment variable $classes (space separated). The first class has lowest priority.</dd> 
<dt><b>-C </b><i>file</i></dt> 
<dd>Read classes from <i>file</i>. Lines can contain multiple classes which are space separated. Lines starting with # are comments.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete target file if no class applies.</dd> 
<dt><b>-D</b></dt> 
<dd>Create debugging output.</dd> 
<dt><b>-F </b><i>file</i></dt> 
<dd>Read list of sources from <i>file</i>. One SOURCE per line.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-H</b></dt> 
<dd>If source is a symbolic link, make destination a symbolic link too.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore warnings about no matching class and non-existing source directories. These warnings will not set the exit code to 1.</dd> 
<dt><b>-I </b><i>dir[,dir]</i></dt> 
<dd>Override list of ignored directories when recursing. If not given, it is taken from $FCOPY_IGNOREDIRS and as a last chance an internal list of known revision control system's metadata is used (CVS, .cvs, {arch}, .arch-ids).</dd> 
<dt><b>-l</b></dt> 
<dd>Do not copy if destination is a symbolic link</dd> 
<dt><b>-L </b><i>file</i></dt> 
<dd>Log SOURCE and used class to <i>file</i>. Output format is <br/> SOURCE CLASS COMMENT <br/> where COMMENT gives some information about why the file has been preserved. If not specified and $LOGDIR is set, use $LOGDIR/fcopy.log.</dd> 
<dt><b>-m </b><i>user,group,mode</i></dt> 
<dd>Set user, group and mode for all copied files (mode as octal number, user and group numeric id or name). If not specified, use file file-modes or data of source file.</dd> 
<dt><b>-M </b></dt> 
<dd>Use default values for user, group and mode. This is equal to -m root,root,0644</dd> 
<dt><b>-n </b></dt> 
<dd>Print the commands, but do not execute them. This is like --dry-run in other programs. You can enable it for all calls of fcopy by setting the environment variable $FCOPY_DRYRUN.</dd> 
<dt><b>-r</b></dt> 
<dd>Copy recursively (traverse down the tree). Copy all files below SOURCE. These are all subdirectory leaves in the SOURCE tree. Ignore &quot;ignored&quot; directories (see &quot;-I&quot; for details).</dd> 
<dt><b>-s </b><i>source_dir</i></dt> 
<dd>Look for SOURCE files relative to <i>source_dir</i>. Use $FAI/files if not specified.</dd> 
<dt><b>-S </b></dt> 
<dd>Enable variable substitution. Every occurrence of the pattern {%varname%} will be substituted by the value of the shell variable $varname which is mostly set in class/CLASSNAME.var. You can enable it for all calls of fcopy by setting the environment variable $FCOPY_SUBSTITUTE. Variable substitution is done before the execution of the preinst script.</dd> 
<dt><b>-t </b><i>target_dir</i></dt> 
<dd>Copy files relative to <i>target_dir</i>. Use $FAI_ROOT if not specified.</dd> 
<dt><b>-U</b></dt> 
<dd>If in softupdate mode skip this entire fcopy command.</dd> 
<dt><b>-v</b></dt> 
<dd>Create verbose output.  </dd>
</dl> <h2>SCRIPTS</h2>
<dl> 
<dt><b>preinst</b></dt> 
<dd>If a file 'preinst' exists and is executable, it is used in the following way:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>a temporary copy of the file for the used class is created</dd> 
<dt>2.</dt> 
<dd>preinst is called with the used class and the full pathname to this temporary copy (you can do in-place substitutions or other modifications on this copy)</dd> 
<dt>3.</dt> 
<dd>the copy is compared to the destination and replaces it only if there are any differences and if the preinst scripts has a exit code zero.</dd>
</dl> 
<dl> 
<dt><b>postinst</b></dt> 
<dd>If a file 'postinst' exists and is executable, it is called after successfully having copied the file. It is called with two parameters, the class being used and the full pathname to the target file. The variable ROOTCMD is set, so you can prepend it to commands which should be executed in the newly installed system.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose the source directory /files/etc/X11/xorg.conf consists of the following files:</p>
<p>CAD DEFAULT LAB MACH64 server1 ant04 postinst</p>
<p>Each file is an instance of a xorg.conf file for a different Xserver configuration. The command</p>
<p> <br/> # fcopy -s /files -t /target /etc/X11/xorg.conf</p>
<p>copies one of these files from the directory /files/etc/X11/xorg.conf to the file /target/etc/xorg.conf. For all defined classes, fcopy looks if a corresponding file exists. The class with the highest priority that matches an existing file name will be used for copying. Here are examples of defined classes for different hosts and the file which will be copied by fcopy.</p>

<dl> 
<dt> Host belongs to the classes</dt> 
<dd>File used for copy  </dd> 
<dt> DEFAULT,LAB,server3</dt> 
<dd>LAB</dd> 
<dt> DEFAULT,CAD,server1</dt> 
<dd>server1</dd> 
<dt> DEFAULT,MACH64,ant01</dt> 
<dd>MACH64</dd> 
<dt> DEFAULT,TFT,ant13</dt> 
<dd>DEFAULT server1   </dd>
</dl>
<p>In FAI the list of defined classes starts with DEFAULT and the last class is the hostname. DEFAULT is only used when no file for another class exists. If a file is equal to the hostname, this will be used, since hostname should always be the last class.</p>
<p>User, group and permissions for the files can be defined in several ways. The file file-modes in the source directory has the highest priority, followed by modes specified by -m/-M. If neither applies, the modes from the source file are used.</p>
<p>The file file-modes in the source directory can contain one line for each class. The space separated parameters are:</p>
<p>owner group mode class</p>
<p>Where owner and group can be specified by numeric id or by name. The file permissions are defined by mode, which must be octal. If class is missing, the data is used for all other classes, for which no data is defined. If neither -m or file-modes data is available, the user, group and mode of the source file will be used for the target file.</p>
<p>Missing subdirectories for the target file are created with mode 0755. If the destination file already exists and is different from the source file, the suffix .pre_fcopy is appended to the old version of the target file. If source and target files are equal, no copy is performed. A copied file gets the same access and modification time as the source file, not the time of the copy. If the file postinst exists, it will be executed after the file was copied.</p>
 <h2>NOTES</h2>
<p>Do not create a file DEFAULT if no reasonable default configuration file can be used. It's better to exit with an error than to copy a wrong configuration file.</p>
<p>This command can also be used to maintain your configuration files on a huge number of hosts.</p> <h2>SEE ALSO</h2>
<p><i>ftar</i>(8)</p>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fcopy. The FAI homepage is https://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt; <br/> Henning Glawe &lt;glaweh@physik.fu-berlin.de&gt;</p>
