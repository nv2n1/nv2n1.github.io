---
title: "eza_colors(5)"
name: "eza_colors"
section: "5"
letter: "e"
url: "/docs/linux/man/5-eza_colors/"
description: "eza_colors – customising the file and UI colours of eza"
---

<p>eza_colors – customising the file and UI colours of eza</p> <h2>SYNOPSIS</h2>
<p>The EZA_COLORS environment variable can be used to customise the colours that eza uses to highlight file names, file metadata, and parts of the UI.</p><p>You can use the dircolors program to generate a script that sets the variable from an input file, or if you don’t mind editing long strings of text, you can just type it out directly. These variables have the following structure:</p><ul> <li>A list of key-value pairs separated by ‘=’, such as ‘*.txt=32’.</li> <li>Multiple ANSI formatting codes are separated by ‘;’, such as ‘*.txt=32;1;4’.</li> <li>Finally, multiple pairs are separated by ‘:’, such as ‘*.txt=32:*.mp3=1;35’.</li>
</ul><p>The key half of the pair can either be a two-letter code or a file glob, and anything that’s not a valid code will be treated as a glob, including keys that happen to be two letters long.</p><p>For backwards compatibility EXA_COLORS environment variables is checked if EZA_COLORS is unset.</p><h2>EXAMPLES</h2>
<dl> 
<dt>EZA_COLORS=&quot;uu=0:gu=0&quot;</dt> 
<dd>Disable the “current user” highlighting</dd> 
<dt>EZA_COLORS=&quot;da=32&quot;</dt> 
<dd>Turn the date column green</dd> 
<dt>EZA_COLORS=&quot;Vagrantfile=1;4;33&quot;</dt> 
<dd>Highlight Vagrantfiles</dd> 
<dt>EZA_COLORS=&quot;*.zip=38;5;125&quot;</dt> 
<dd>Override the existing zip colour</dd> 
<dt>EZA_COLORS=&quot;*.md=38;5;121:*.log=38;5;248&quot;</dt> 
<dd>Markdown files a shade of green, log files a shade of grey</dd>
</dl> <h2>LIST OF CODES</h2>
<p>LS_COLORS can use these ten codes:</p>
<dl> 
<dt>di</dt> 
<dd>directories</dd> 
<dt>ex</dt> 
<dd>executable files</dd> 
<dt>fi</dt> 
<dd>regular files</dd> 
<dt>pi</dt> 
<dd>named pipes</dd> 
<dt>so</dt> 
<dd>sockets</dd> 
<dt>bd</dt> 
<dd>block devices</dd> 
<dt>cd</dt> 
<dd>character devices</dd> 
<dt>ln</dt> 
<dd>symlinks</dd> 
<dt>or</dt> 
<dd>symlinks with no target</dd>
</dl>
<p>EZA_COLORS can use many more:</p>
<dl> 
<dt>oc</dt> 
<dd>the permissions displayed as octal</dd> 
<dt>ur</dt> 
<dd>the user-read permission bit</dd> 
<dt>uw</dt> 
<dd>the user-write permission bit</dd> 
<dt>ux</dt> 
<dd>the user-execute permission bit for regular files</dd> 
<dt>ue</dt> 
<dd>the user-execute for other file kinds</dd> 
<dt>gr</dt> 
<dd>the group-read permission bit</dd> 
<dt>gw</dt> 
<dd>the group-write permission bit</dd> 
<dt>gx</dt> 
<dd>the group-execute permission bit</dd> 
<dt>tr</dt> 
<dd>the others-read permission bit</dd> 
<dt>tw</dt> 
<dd>the others-write permission bit</dd> 
<dt>tx</dt> 
<dd>the others-execute permission bit</dd> 
<dt>su</dt> 
<dd>setuid, setgid, and sticky permission bits for files</dd> 
<dt>sf</dt> 
<dd>setuid, setgid, and sticky for other file kinds</dd> 
<dt>xa</dt> 
<dd>the extended attribute indicator</dd> 
<dt>sn</dt> 
<dd>the numbers of a file’s size (sets nb, nk, nm, ng and nt)</dd> 
<dt>nb</dt> 
<dd>the numbers of a file’s size if it is lower than 1 KB/Kib</dd> 
<dt>nk</dt> 
<dd>the numbers of a file’s size if it is between 1 KB/KiB and 1 MB/MiB</dd> 
<dt>nm</dt> 
<dd>the numbers of a file’s size if it is between 1 MB/MiB and 1 GB/GiB</dd> 
<dt>ng</dt> 
<dd>the numbers of a file’s size if it is between 1 GB/GiB and 1 TB/TiB</dd> 
<dt>nt</dt> 
<dd>the numbers of a file’s size if it is 1 TB/TiB or higher</dd> 
<dt>sb</dt> 
<dd>the units of a file’s size (sets ub, uk, um, ug and ut)</dd> 
<dt>ub</dt> 
<dd>the units of a file’s size if it is lower than 1 KB/Kib</dd> 
<dt>uk</dt> 
<dd>the units of a file’s size if it is between 1 KB/KiB and 1 MB/MiB</dd> 
<dt>um</dt> 
<dd>the units of a file’s size if it is between 1 MB/MiB and 1 GB/GiB</dd> 
<dt>ug</dt> 
<dd>the units of a file’s size if it is between 1 GB/GiB and 1 TB/TiB</dd> 
<dt>ut</dt> 
<dd>the units of a file’s size if it is 1 TB/TiB or higher</dd> 
<dt>df</dt> 
<dd>a device’s major ID</dd> 
<dt>ds</dt> 
<dd>a device’s minor ID</dd> 
<dt>uu</dt> 
<dd>a user that’s you</dd> 
<dt>uR</dt> 
<dd>a user that’s root</dd> 
<dt>un</dt> 
<dd>a user that’s someone else</dd> 
<dt>gu</dt> 
<dd>a group that you belong to</dd> 
<dt>gR</dt> 
<dd>a group related to root</dd> 
<dt>gn</dt> 
<dd>a group you aren’t a member of</dd> 
<dt>lc</dt> 
<dd>a number of hard links</dd> 
<dt>lm</dt> 
<dd>a number of hard links for a regular file with at least two</dd> 
<dt>ga</dt> 
<dd>a new flag in Git</dd> 
<dt>gm</dt> 
<dd>a modified flag in Git</dd> 
<dt>gd</dt> 
<dd>a deleted flag in Git</dd> 
<dt>gv</dt> 
<dd>a renamed flag in Git</dd> 
<dt>gt</dt> 
<dd>a modified metadata flag in Git</dd> 
<dt>gi</dt> 
<dd>an ignored flag in Git</dd> 
<dt>gc</dt> 
<dd>a conflicted flag in Git</dd> 
<dt>Gm</dt> 
<dd>main branch of repo</dd> 
<dt>Go</dt> 
<dd>other branch of repo</dd> 
<dt>Gc</dt> 
<dd>clean branch of repo</dd> 
<dt>Gd</dt> 
<dd>dirty branch of repo</dd> 
<dt>xx</dt> 
<dd>“punctuation”, including many background UI elements</dd> 
<dt>da</dt> 
<dd>a file’s date</dd> 
<dt>in</dt> 
<dd>a file’s inode number</dd> 
<dt>bl</dt> 
<dd>a file’s number of blocks</dd> 
<dt>hd</dt> 
<dd>the header row of a table</dd> 
<dt>lp</dt> 
<dd>the path of a symlink</dd> 
<dt>cc</dt> 
<dd>an escaped character in a filename</dd> 
<dt>bO</dt> 
<dd>the overlay style for broken symlink paths</dd> 
<dt>sp</dt> 
<dd>special (not file, dir, mount, exec, pipe, socket, block device, char device, or link)</dd> 
<dt>mp</dt> 
<dd>a mount point</dd> 
<dt>im</dt> 
<dd>a regular file that is an image</dd> 
<dt>vi</dt> 
<dd>a regular file that is a video</dd> 
<dt>mu</dt> 
<dd>a regular file that is lossy music</dd> 
<dt>lo</dt> 
<dd>a regular file that is lossless music</dd> 
<dt>cr</dt> 
<dd>a regular file that is related to cryptography (ex: key or certificate)</dd> 
<dt>do</dt> 
<dd>a regular file that is a document (ex: office suite document or PDF)</dd> 
<dt>co</dt> 
<dd>a regular file that is compressed</dd> 
<dt>tm</dt> 
<dd>a regular file that is temporary (ex: a text editor’s backup file)</dd> 
<dt>cm</dt> 
<dd>a regular file that is a compilation artifact (ex: Java class file)</dd> 
<dt>bu</dt> 
<dd>a regular file that is used to build a project (ex: Makefile)</dd> 
<dt>sc</dt> 
<dd>a regular file that is source code</dd> 
<dt>ic</dt> 
<dd>the icon (this is optional, if not set the icon color matches the file name’s)</dd> 
<dt>Sn</dt> 
<dd>No security context on a file</dd> 
<dt>Su</dt> 
<dd>SELinux user</dd> 
<dt>Sr</dt> 
<dd>SELinux role</dd> 
<dt>St</dt> 
<dd>SELinux type</dd> 
<dt>Sl</dt> 
<dd>SELinux level</dd> 
<dt>ff</dt> 
<dd>BSD file flags</dd>
</dl>
<p>Values in EXA_COLORS override those given in LS_COLORS, so you don’t need to re-write an existing LS_COLORS variable with proprietary extensions.</p> <h2>LIST OF STYLES</h2>
<p>Unlike some versions of ls, the given ANSI values must be valid colour codes: eza won’t just print out whichever characters are given.</p>
<p>The codes accepted by eza are:</p>
<dl> 
<dt>1</dt> 
<dd>for bold</dd> 
<dt>2</dt> 
<dd>for dimmed</dd> 
<dt>3</dt> 
<dd>for italic</dd> 
<dt>4</dt> 
<dd>for underline</dd> 
<dt>31</dt> 
<dd>for red text</dd> 
<dt>32</dt> 
<dd>for green text</dd> 
<dt>33</dt> 
<dd>for yellow text</dd> 
<dt>34</dt> 
<dd>for blue text</dd> 
<dt>35</dt> 
<dd>for purple text</dd> 
<dt>36</dt> 
<dd>for cyan text</dd> 
<dt>37</dt> 
<dd>for white text</dd> 
<dt>90</dt> 
<dd>for dark gray text</dd> 
<dt>91</dt> 
<dd>for bright red text</dd> 
<dt>92</dt> 
<dd>for bright green text</dd> 
<dt>93</dt> 
<dd>for bright yellow text</dd> 
<dt>94</dt> 
<dd>for bright blue text</dd> 
<dt>95</dt> 
<dd>for bright purple text</dd> 
<dt>96</dt> 
<dd>for bright cyan text</dd> 
<dt>97</dt> 
<dd>for bright text</dd> 
<dt>38;5;nnn</dt> 
<dd>for a colour from 0 to 255 (replace the nnn part)</dd>
</dl>
<p>Many terminals will treat bolded text as a different colour, or at least provide the option to.</p>
<p>eza provides its own built-in set of file extension mappings that cover a large range of common file extensions, including documents, archives, media, and temporary files. Any mappings in the environment variables will override this default set: running eza with LS_COLORS=&quot;*.zip=32&quot; will turn zip files green but leave the colours of other compressed files alone.</p>
<p>You can also disable this built-in set entirely by including a reset entry at the beginning of EZA_COLORS. So setting EZA_COLORS=&quot;reset:*.txt=31&quot; will highlight only text files; setting EZA_COLORS=&quot;reset&quot; will highlight nothing.</p> <h2>AUTHOR</h2>
<p>eza is maintained by Christina Sørensen and many other contributors.</p>
<p><b>Source code:</b> https://github.com/eza-community/eza</p>
<p><b>Contributors:</b> https://github.com/eza-community/eza/graphs/contributors</p>
<p>Our infinite thanks to Benjamin ‘ogham’ Sago and all the other contributors of exa, from which eza was forked.</p> <h2>SEE ALSO</h2>
<ul> <li><b>eza</b>(1)</li> <li><b>eza_colors-explanation</b>(5)</li>
</ul>
