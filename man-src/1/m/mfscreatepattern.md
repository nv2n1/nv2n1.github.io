---
title: "mfscreatepattern(1)"
name: "mfscreatepattern"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfscreatepattern/"
description: "mfspatadmin – MooseFS patterns administration tool"
---

<p>mfspatadmin – <b>MooseFS</b> patterns administration tool</p> <h2>SYNOPSIS</h2>
<p>mfscreatepattern [-?] [-M MOUNTPOINT] -n pattern [-u uid] [-g gid] [-p priority] [-c storage_class] [-t trash_retention] [-f eattr]</p><p>mfsdeletepattern [-?] [-M MOUNTPOINT] -n pattern [-u uid] [-g gid]</p><p>mfslistpattern [-?] [-M MOUNTPOINT]</p><h2>DESCRIPTION</h2>
<p>This is a set of tools for managing patterns, which are used to override storage classes, trash retention and/or extra attributes whenever a new file is created or an existing file is renamed.</p>
<p><b>mfscreatepattern</b> adds new pattern definition, described below.</p>
<p><b>mfsdeletepattern</b> removes specific pattern definition</p>
<p><b>mfslistpattern</b> lists all the pattern definitions</p> <h2>OPTIONS</h2>
<p><b>-n</b> defines pattern that will be matched against file names. This is simple GLOB format (see below). This option must be defined for <b>add</b> and <b>delete</b> commands</p>
<p><b>-u</b> defines user id that has to be equal to effective user id of the user that creates or renames a file. If not specified, user id will not be checked on match.</p>
<p><b>-g</b> defines group id that has to be equal to one of the group ids of the user that creates or renames a file. If not specified, group id will not be checked on match.</p>
<p><b>-p</b> priority of match. When there are more patterns that match a file name, patterns with higher priority take precedence. Priority can be defined as a value between <b>0</b> (lowest) and <b>255</b> (highest). If not specified, default value of <b>128</b> is used. If two or more patterns with the same priority match a file name (with highest possible priority for that file), only one (unspecified) of them will be used.</p>
<p><b>-c</b> name of storage class that will be set on match</p>
<p><b>-t</b> value of trash retention that will be set on match; minimum unit is hours, for value formatting see TIME</p>
<p><b>-f</b> names of flags, separated by commas, that will be set on match. Each flag <b>must</b> be preceded with either '+' or '-' sign, meaning that this flag should be set on or off, respectively. For description of flags refer to <b>mfseattr</b>(1).</p>
<p><b>-M</b> <b>MooseFS</b> mount point, doesn't need to be specified if a tool is run inside <b>MooseFS</b> mounted directory or <b>MooseFS</b> is mounted in /mnt/mfs/</p>
<p><b>-?</b> displays short usage message</p>
<p>At least one of the <b>-c</b>, <b>-t</b>, <b>-f</b> options must be defined for <b>add</b> command.</p> <h2>NOTES</h2> <h3>TIME</h3>
<p>For variables that define time without requiring a single, specific unit, time can be defined as a number of seconds or hours (integer), depending on minimum unit for the variable, or as a time period in one of two possible formats:</p>
<p>first format: #.#T where T is one of: s-seconds, m-minutes, h-hours, d-days or w-weeks; fractions of minimum unit will be rounded</p>
<p>second format: #w#d#h#m#s, any number of definitions can be omitted, but the remaining definitions must be in order (so #d#m is still a valid definition, but #m#d is not); ranges: s,m: 0 to 59, h: 0 to 23, d: 0 t o 6, w is unlimited and the first definition is also always unlimited (i.e. for #d#h#m d will be unlimited)</p>
<p>If a minimum unit of a variable is larger than seconds, units below the minimum one will not be accepted. For example, a variable that has hours as a minimum unit will not accept s and m units.</p>
<p>Examples:</p>
<p>1.5d is the same as 1d12h, is the same as 36h</p>
<p>2.5w is the same as 2w3d12h, is the same as 420h; 2w84h is not a valid time period (h is not the first definition, so it is bound by range 0 to 23)</p> <h3>PATTERN DEFINITION</h3>
<p>Pattern is a string with optional wildcards (similar to UNIX glob). Recognized wildcards:</p>
<p><b>*</b> - matches any number of any characters including none</p>
<p><b>?</b> - matches any single character</p>
<p><b>[</b><i>abc</i><b>]</b> - matches one character given in the bracket</p>
<p><b>[</b><i>FROM</i><b>-</b><i>TO</i><b>]</b> - matches one character from the range given in the bracket</p>
<p><b>[!</b><i>abc</i><b>]</b> - matches one character that is not given in the bracket</p>
<p><b>[!</b><i>FROM</i><b>-</b><i>TO</i><b>]</b> - matches one character that is not from the range given in the bracket</p>
<p>Examples of patterns:</p>
<p><b>exactname</b> - matches file with name 'exactname' only</p>
<p><b>*.txt</b> - matches any 'text' file (formally file with name suffix '.txt').</p>
<p><b>myproject*</b> - matches any file with name prefix 'myproject'.</p>
<p><b>letter[0-9]</b> - matches files with names 'letter0', 'letter1', 'letter2', ... 'letter9'.</p>
<p><b>[CB]at</b> - matches files with names 'Cat' and 'Bat'.</p>
<p><b>[!0-9]*</b> - matches files with names that don't start with a digit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1), <b>mfssclass</b>(1), <b>mfseattr</b>(1)</p>
