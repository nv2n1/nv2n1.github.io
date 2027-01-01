---
title: "getDirectoryContents(3)"
name: "getdirectorycontents"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdirectorycontents/"
description: "cdk_compat – Cdk4 compatibility functions"
---

<p>cdk_compat – <i>Cdk4</i> compatibility functions</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk_compat.h&gt;</code></pre><dl> 
<dt><b>int getDirectoryContents (</b></dt> 
<dd> <pre><b>char *directory</b><i>,</i>
<b>char **list</b><i>,</i>
<b>int </b><i>maxListSize</i><b>);</b></pre> </dd> 
<dt><b>int readFile (</b></dt> 
<dd> <pre><b>char *</b><i>filename</i><b>,</b>
<b>char **</b><i>info</i><b>,</b>
<b>int </b><i>maxlines</i><b>);</b></pre> </dd> 
<dt><b>int splitString (</b></dt> 
<dd> <pre><b>char *</b><i>string</i><b>,</b>
<b>char **</b><i>items</i><b>,</b>
<b>char </b><i>splitChar</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>These functions and macros make it simpler to port applications from the older Cdk4 library to Cdk5.</p>
<p>A few functions are deprecated in Cdk5, because they rely upon the caller to know in advance the size of data which will be returned by the function.</p>
<p>Additionally, some macros are deprecated because they serve no realistic purpose: they have direct (standard) equivalents in all modern curses implementations.</p>
<p>Finally, a few macro definitions are added to iron out naming inconsistencies across the Cdk4 header files.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>getDirectoryContents</b></dt> 
<dd>This opens the current directory and reads the contents. Use <b>CDKgetDirectoryContents()</b> in new code.</dd> 
<dt><b>readFile</b></dt> 
<dd>This reads a file and sticks it into the <b>char **</b> provided. Use <b>CDKreadFile()</b> for new code.</dd> 
<dt><b>splitString</b></dt> 
<dd>This splits a string into one or more parts given the split character. Use <b>CDKsplitString()</b> for new code.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start the porting process by changing the <b>#include</b>'s to use</p>
<p>#include &lt;cdk_compat.h&gt;</p>
<p>rather than</p>
<p>#include &lt;cdk.h&gt;</p><p>Some adjustments of course are needed to make your compiler see the compatibility header file. A separate name was chosen so that it in turn can (by adjusting the include path) include either the old Cdk4 <b>cdk.h</b> or the new. If the old is included, you should link your program against the old library. Likewise, including the new requires that you link against the new library.</p><p>That is the first step: making your program compile using the compatibility header file using the old headers and library.</p>
<p>The next step is to get it to compile against the new headers and library. Most of the changes will require modifying bare references to certain pointers to wrap them with the <b>ObjOf()</b> and <b>ScreenOf()</b> macros. New Cdk uses these to provide functions which are easily shared among the different widget types. Your compiler should be able to tell you where the changes should be made. See the example programs which are included with Cdk as a guide.</p>
<p>That is the hard part of porting. But even for a large program, the changes can be made simply: there are not that many types of change to make. At the end of this step, you should still be able to build and run your program against the old headers and library. It is reasonably likely that you can do the same with the new headers and library. By using the same source for old/new versions of Cdk, you can test and verify that your program still works properly after these modifications.</p>
<p>Finally, unless this is a purely academic exercise, you will want to remove references to the deprecated functions and macros.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk_objs/">cdk_objs</a></b>(3), <b><a href="/docs/linux/man/3-cdk_util/">cdk_util</a></b>(3)</p>
