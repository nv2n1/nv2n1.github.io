---
title: "netad(1)"
name: "netad"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netad/"
description: "nad – Netatalk AppleDouble file utility suite"
---

<p>nad - Netatalk AppleDouble file utility suite</p> <h2>Synopsis</h2>
<p>nad [-F configfile] [ls | cp | mv | rm | mkdir | rmdir | set | find] […]</p><p>nad [-v | --version]</p><h2>Description</h2>
<p><b>nad</b> is a file utility suite that can be used on a Netatalk host to manipulate files and directories in AFP shared volumes. AppleDouble data, which could be one of extended attributes of files, ._ files, or files in <b>.AppleDouble</b> directories, as well as the CNID databases are updated appropriately when files in the shared Netatalk volume are modified.</p>
<p>Using <b>nad</b> is preferable over the operating system’s native file operation commands on files and directories in a Netatalk shared volume, because it preserves the integrity of Mac OS metadata and accuracy of the CNID database.</p>
<p>It depends on Netatalk running on the host system and the AFP volume being shared by Netatalk.</p>
<p>Only users with appropriate permissions to access the files and directories can use <b>nad</b> to manipulate them. It is sensitive to afp.conf settings such as <i>valid users</i> and <i>invalid users</i>.</p> <h2>Options</h2>
<p><b>-F</b> <i>configfile</i></p> <p>Use <i>configfile</i> as the full path to the Netatalk configuration file.</p> <h2>Available Commands</h2>
<p>List files and directories.</p> <p>nad ls [-adlRu] {file|directory […]}</p> <p>Copy files and directories.</p> <p>nad cp [-aipvf] {src_file} {dst_file}</p>
<p>nad cp -R [-aipvf] {src_file|src_directory …} {dst_directory}</p> <p>Move files and directories.</p> <p>nad mv [-finv] {src_file} {dst_file}</p>
<p>nad mv [-finv] {src_file|src_directory …} {dst_directory}</p> <p>Remove files and directories.</p> <p>nad rm [-Rv] {file|directory}</p> <p>Create directories.</p> <p>nad mkdir [-pv] {directory […]}</p> <p>Remove empty directories.</p> <p>nad rmdir [-pv] {directory […]}</p> <p>Set metadata on files.</p> <p>nad set [-t type] [-c creator] [-l label] [-f flags] [-a attributes] {file}</p> <p>Find files and directories.</p> <p>nad find [-v volume_path] {name}</p> <p>Show version.</p> <p>nad -v | --version</p> <h2>nad ls</h2>
<p>List files and directories in an AFP volume. AppleDouble metadata and CNIDs are displayed in long output mode.</p>
<p>Options:</p>
<p><b>-a</b></p> <p>Include directory entries whose names begin with a dot (.)</p> <p><b>-d</b></p> <p>Directories are listed as plain files</p> <p><b>-l</b></p> <p>Long output, list AFP info</p> <p><b>-R</b></p> <p>List subdirectories recursively</p> <p><b>-u</b></p> <p>List UNIX info</p> <p><i>Long output description</i></p>
<dl> 
 
<dd> <pre>&lt;unixinfo&gt; &lt;FinderFlags&gt; &lt;AFP Attributes&gt; &lt;Color&gt; &lt;Type&gt; &lt;Creator&gt; &lt;CNID from AppleDouble&gt; &lt;name&gt;
FinderFlags (valid for (f)iles and/or (d)irectories):
  d = On Desktop                      (f/d)
  e = Hidden extension                (f/d)
  m = Shared (can run multiple times) (f)
  n = No INIT resources               (f)
  i = Inited                          (f/d)
  c = Custom icon                     (f/d)
  t = Stationery                      (f)
  s = Name locked                     (f/d)
  b = Bundle                          (f/d)
  v = Invisible                       (f/d)
  a = Alias file                      (f/d)
AFP Attributes:
  y = System                          (f/d)
  w = No write                        (f)
  p = Needs backup                    (f/d)
  r = No rename                       (f/d)
  l = No delete                       (f/d)
  o = No copy                         (f)
Note: any letter appearing in uppercase means the flag is set but it's a directory for which the flag is not allowed.
</pre> </dd>
</dl> <h2>nad cp</h2>
<p>Copy files and directories in an AFP volume.</p>
<p>In the first synopsis form, the cp utility copies the contents of the src_file to the dst_file. In the second synopsis form, the contents of each named src_file is copied to the destination dst_directory. The names of the files themselves are not changed. If cp detects an attempt to copy a file to itself, the copy will fail.</p>
<p>When a copy targeting an AFP volume is detected, its CNID database daemon is connected and all copies will also go through the CNID database. AppleDouble data are also copied and created as needed when the target is an AFP volume.</p>
<p>Options:</p>
<p><b>-a</b></p> <p>Archive mode. Same as <b>-Rp</b>.</p> <p><b>-f</b></p> <p>For each existing destination pathname, remove it and create a new file, without prompting for confirmation regardless of its permissions. (The <b>-f</b> option overrides any previous <b>-i</b> or <b>-n</b> options.)</p> <p><b>-i</b></p> <p>Cause cp to write a prompt to the standard error output before copying a file that would overwrite an existing file. If the response from the standard input begins with the character ‘y’ or ‘Y’, the file copy is attempted. (The <b>-i</b> option overrides any previous <b>-f</b> or <b>-n</b> options.)</p> <p><b>-n</b></p> <p>Do not overwrite an existing file. (The <b>-n</b> option overrides any previous <b>-f</b> or <b>-i</b> options.)</p> <p><b>-p</b></p> <p>Cause cp to preserve the following attributes of each source file in the copy: modification time, access time, file flags, file mode, user ID, and group ID, as allowed by permissions. If the user ID and group ID cannot be preserved, no error message is displayed and the exit value is not altered.</p> <p><b>-R</b></p> <p>If src_file designates a directory, cp copies the directory and the entire subtree connected at that point. If the src_file ends in a /, the contents of the directory are copied rather than the directory itself.</p> <p><b>-v</b></p> <p>Cause cp to be verbose, showing files as they are copied.</p> <p><b>-x</b></p> <p>File system mount points are not traversed.</p> <h2>nad mv</h2>
<p>Move files and directories.</p>
<p>Move files around within an AFP volume, updating the CNID database as needed. If either condition below is true, the files are copied and removed from the source.</p>
<dl> 
<dt>•</dt> 
<dd>source or destination is not an AFP volume</dd> 
<dt>•</dt> 
<dd>source AFP volume != destination AFP volume</dd>
</dl>
<p>Options:</p>
<p><b>-f</b></p> <p>Do not prompt for confirmation before overwriting the destination path. (The <b>-f</b> option overrides any previous <b>-i</b> or <b>-n</b> options.)</p> <p><b>-i</b></p> <p>Cause mv to write a prompt to standard error before moving a file that would overwrite an existing file. If the response from the standard input begins with the character `y’ or `Y’, the move is attempted. (The <b>-i</b> option overrides any previous <b>-f</b> or <b>-n</b> options.)</p> <p><b>-n</b></p> <p>Do not overwrite an existing file. (The <b>-n</b> option overrides any previous <b>-f</b> or <b>-i</b> options.)</p> <p><b>-v</b></p> <p>Cause mv to be verbose, showing files after they are moved.</p> <h2>nad rm</h2>
<p>Remove files and directories in an AFP volume.</p>
<p>The rm utility attempts to remove the non-directory type files specified on the command line. The corresponding CNIDs are deleted from the volume’s database, and AppleDouble metadata is removed.</p>
<p>The options are as follows:</p>
<p><b>-R</b></p> <p>Attempt to remove the file hierarchy rooted in each file argument.</p> <p><b>-v</b></p> <p>Be verbose when deleting files, showing them as they are removed.</p> <h2>nad mkdir</h2>
<p>Create directories in an AFP volume. The corresponding CNIDs are added to the volume’s database, and AppleDouble metadata is initialized.</p>
<p>The options are as follows:</p>
<p><b>-p</b></p> <p>Create intermediate directories as required. If an intermediate or the target directory already exists, it is not considered an error.</p> <p><b>-v</b></p> <p>Be verbose when creating directories, showing them as they are created.</p> <h2>nad rmdir</h2>
<p>Remove empty directories in an AFP volume. The corresponding CNIDs are deleted from the volume’s database, and AppleDouble metadata is removed.</p>
<p>The volume root directory and its parent directories cannot be removed.</p>
<p>The options are as follows:</p>
<p><b>-p</b></p> <p>Each operand is treated as a pathname of which all components will be removed, if they are empty, starting with the last most component. Will not remove the volume root directory or its parents.</p> <p><b>-v</b></p> <p>Be verbose when removing directories, showing them as they are removed.</p> <h2>nad set</h2>
<p>Set metadata on files.</p>
<p>The set utility alters metadata on files within an AFP volume.</p>
<p>The options are as follows:</p>
<p><b>-t</b> <i>type</i></p> <p>Change a file’s four character file type.</p> <p><b>-c</b> <i>creator</i></p> <p>Change a file’s four character creator type.</p> <p><b>-l</b> <i>label</i></p> <p>Change a file’s color label. See list below for available colors.</p> <p><b>-f</b> <i>flags</i></p> <p>Change a file’s Finder flags. See list below for available flags. Uppercase letter sets the flag, lowercase removes the flag.</p> <p><b>-a</b> <i>attributes</i></p> <p>Change a file’s attributes. See list below for available attributes. Uppercase letter sets the flag, lowercase removes the flag.</p> <h3>Flag descriptions</h3>
<dl> 
 
<dd> <pre>Color Labels:
  none | grey | green | violet | blue | yellow | red | orange
Finder Flags (valid for (f)iles and/or (d)irectories):
  d = On Desktop                      (f/d)
  e = Hidden extension                (f/d)
  m = Shared (can run multiple times) (f)
  n = No INIT resources               (f)
  i = Inited                          (f/d)
  c = Custom icon                     (f/d)
  t = Stationery                      (f)
  s = Name locked                     (f/d)
  b = Bundle                          (f/d)
  v = Invisible                       (f/d)
  a = Alias file                      (f/d)
AFP Attributes:
  y = System                          (f/d)
  w = No write                        (f)
  p = Needs backup                    (f/d)
  r = No rename                       (f/d)
  l = No delete                       (f/d)
  o = No copy                         (f)
</pre> </dd>
</dl> <h2>nad find</h2>
<p>Find files and directories in an AFP volume.</p>
<p>This returns a list of paths that wholly or partially match the given name.</p>
<p>It takes one option:</p>
<p><b>-v</b> <i>path</i></p> <p>Use path to the shared volume to search rather than the current working directory.</p> <h2>Examples</h2>
<p>List files in a shared AFP volume:</p>
<dl> 
 
<dd> <pre>$ nad ls -al /srv/afpshare
---Nic-s--- ------ --- ---- ----           2   .
----------- ------ --- ---- ----           1   ..
----i---b-- ------ --- APPL SBMC          40   AppleShare IP Browser
---------v- ------ --- ---- ----          36   Network Trash Folder
-------s-v- ------ --- ---- ----          35   TheVolumeSettingsFolder
----ic-s--- ------ gre PNGf GKON          39   picture 1.png
----ic----- ------ --- PNGf GKON          41   picture 2.png
----ic----- ------ --- PNGf GKON          42   picture 3.png
</pre> </dd>
</dl>
<p>Legend:</p>
<dl> 
<dt>•</dt> 
<dd>column 1: Finder flags</dd> 
<dt>•</dt> 
<dd>column 2: AFP attributes</dd> 
<dt>•</dt> 
<dd>column 3: color label</dd> 
<dt>•</dt> 
<dd>column 4: type</dd> 
<dt>•</dt> 
<dd>column 5: creator</dd> 
<dt>•</dt> 
<dd>column 6: CNID from AppleDouble</dd> 
<dt>•</dt> 
<dd>column 7: file name</dd>
</dl>
<p>Find files with “Report” in the name in the shared AFP volume at /srv/afpshare:</p>
<dl> 
 
<dd> <pre>$ nad find -v /srv/afpshare Report
/srv/afpshare/Documents/2025/Report January 2025.doc
/srv/afpshare/Documents/2024/Report December 2024.doc
/srv/afpshare/Documents/Report Template.doc
</pre> </dd>
</dl> <h2>See also</h2>
<p>dbd(1), addump(1)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
