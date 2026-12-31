---
title: "mrmopenhierarchy(3)"
name: "mrmopenhierarchy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrmopenhierarchy/"
description: "MrmOpenHierarchy – Allocates a hierarchy ID and opens all the UID files in the hierarchy \"MrmOpenHierarchy\" \"uil functions\" \"MrmOpenHierarchy\""
---

<p><b>MrmOpenHierarchy</b> – Allocates a hierarchy ID and opens all the UID files in the hierarchy &quot;MrmOpenHierarchy&quot; &quot;uil functions&quot; &quot;MrmOpenHierarchy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Mrm/MrmPublic.h&gt;
Cardinal MrmOpenHierarchy(
MrmCount num_files,
String file_names_list[],
MrmOsOpenParamPtr *ancillary_structures_list,
MrmHierarchy *hierarchy_id);</code></pre><p>"MRM function" "MrmOpenHierarchy" "MrmOpenHierarchy" "definition"</p><h2>DESCRIPTION</h2>
<p>This routine is obsolete and exists for compatibility with previous releases. It is replaced by <b>MrmOpenHierarchyPerDisplay</b>. <b>MrmOpenHierarchy</b> is identical to <b>MrmOpenHierarchyPerDisplay</b> except that <b>MrmOpenHierarchy</b> does not take a <i>display</i> argument.</p>
<dl> 
<dt><i>num_files</i></dt> 
<dd>Specifies the number of files in the name list.</dd> 
<dt><i>file_names_list</i></dt> 
<dd>Specifies an array of character strings that identify the UID files.</dd> 
<dt><i>ancillary_structures_list</i></dt> 
<dd>A list of operating-system-dependent ancillary structures corresponding to items such as filenames, clobber flags, and so forth. This argument should be NULL for most operations. If you need to reference this structure, see the definition of <b>MrmOsOpenParamPtr</b> in the <b>MrmPublic.h</b> header file for more information.</dd> 
<dt><i>hierarchy_id</i></dt> 
<dd>Returns the search hierarchy ID. The search hierarchy ID identifies the list of UID files that MRM searches (in order) when performing subsequent fetch calls.</dd>
</dl>
<p>Each UID file string in <i>file_names_list</i> can specify either a full pathname or a filename. If a UID file string has a leading slash (/), it specifies a full pathname, and MRM opens the file as specified. Otherwise, the UID file string specifies a filename. In this case, MRM looks for the file along a search path specified by the <b>UIDPATH</b> environment variable or by a default search path, which varies depending on whether or not the <b>XAPPLRESDIR</b> environment variable is set.</p>
<p>The <b>UIDPATH</b> environment variable specifies a search path and naming conventions associated with UID files. It can contain the substitution field <b>%U</b>, where the UID file string from the <i>file_names_list</i> argument to <b>MrmOpenHierarchyPerDisplay</b> is substituted for <b>%U</b>. It can also contain the substitution fields accepted by <b>XtResolvePathname</b>. The substitution field <b>%T</b> is always mapped to <i>uid</i>. The entire path is first searched with <b>%S</b> mapped to <b>.uid</b>. If no file is found, it is searched again with <b>%S</b> mapped to NULL.</p>
<p>If no display is set prior to calling this function, the result of this function's call to <b>XtResolvePathname</b> is undefined.</p>
<p>For example, the following <b>UIDPATH</b> value and <b>MrmOpenHierarchy</b> call cause MRM to open two separate UID files:</p>

<pre>UIDPATH=/uidlib/%L/%U.uid:/uidlib/%U/%L
  static char *uid_files[] = {&quot;/usr/users/me/test.uid&quot;, &quot;test2&quot;};
  MrmHierarchy  *Hierarchy_id;
  MrmOpenHierarchy((MrmCount)2,uid_files, NULL, Hierarchy_id)</pre>
<p>MRM opens the first file, <b>/usr/users/me/test.uid</b>, as specified in the <i>file_names_list</i> argument to <b>MrmOpenHierarchy</b>, because the UID file string in the <i>file_names_list</i> argument specifies a full pathname. MRM looks for the second file, <b>test2</b>, first as <b>/uidlib/%L/test2.uid</b> and second as <b>/uidlib/test2/%L</b>, where the display's language string is substituted for <b>%L</b>.</p>
<p>After <b>MrmOpenHierarchy</b> opens the UID hierarchy, you should not delete or modify the UID files until you close the UID hierarchy by calling <b>MrmCloseHierarchy</b>.</p>
<p>If <b>UIDPATH</b> is not set but the environment variable <b>XAPPLRESDIR</b> is set, MRM searches the following pathnames:</p>
<dl> 
<dt> •</dt> 
<dd><b>%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%L/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%l/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%L/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/%l/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$XAPPLRESDIR/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/include/X11/uid/%U%S</b></dd>
</dl>
<p>If neither <b>UIDPATH</b> nor <b>XAPPLRESDIR</b> is set, MRM searches the following pathnames:</p>
<dl> 
<dt> •</dt> 
<dd><b>%U%S</b></dd> 
<dt> •</dt> 
<dd><b>HOME/%L/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>HOME/%l/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%L/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%l/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>$HOME/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/uid/%N/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%L/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/%l/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/lib/X11/uid/%U%S</b></dd> 
<dt> •</dt> 
<dd><b>/usr/include/X11/uid/%U%S</b></dd>
</dl>
<p>These paths are defaults that vendors may change. For example, a vendor may use different directories for <b>/usr/lib/X11</b> and <b>/usr/include/X11</b>.</p>
<p>The following substitutions are used in these paths:</p>
<dl> 
<dt><b>%U</b></dt> 
<dd>The UID file string, from the <i>file_names_list</i> argument.</dd> 
<dt><b>%N</b></dt> 
<dd>The class name of the application.</dd> 
<dt><b>%L</b></dt> 
<dd>The display's language string. This string is influenced by <b>XtSetLanguageProc</b>. The default string is determined by calling setlocale(<b>LC_ALL, NULL</b>).</dd> 
<dt><b>%l</b></dt> 
<dd>The language component of the display's language string.</dd> 
<dt><b>%S</b></dt> 
<dd>The suffix to the filename. The entire path is first searched with a suffix of <b>.uid</b>. If no file is found, it is searched again with a NULL suffix.</dd>
</dl> <h2>RETURN</h2>
<p>This function returns one of the following status return constants: &quot;MrmSUCCESS&quot; &quot;MrmNOT_FOUND&quot; &quot;MrmFAILURE&quot;</p>
<dl> 
<dt><b>MrmSUCCESS</b></dt> 
<dd>The function executed successfully.</dd> 
<dt><b>MrmNOT_FOUND</b></dt> 
<dd>File not found.</dd> 
<dt><b>MrmFAILURE</b></dt> 
<dd>The function failed.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-mrmopenhierarchyperdisplay/">MrmOpenHierarchyPerDisplay</a></b>(3) and <b><a href="/docs/linux/man/3-mrmclosehierarchy/">MrmCloseHierarchy</a></b>(3).</p>
