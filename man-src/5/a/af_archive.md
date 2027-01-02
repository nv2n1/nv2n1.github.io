---
title: "af_archive(5)"
name: "af_archive"
section: "5"
letter: "a"
url: "/docs/linux/man/5-af_archive/"
description: "af_archive – format of archive files in the Attribute Filesystem"
---

<p>af_archive -- format of archive files in the <i>Attribute Filesystem</i></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;afsys.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>AtFS archive files are used to store the data and attributes of non-busy ASOs. Beside these, some attributes (including all user defined attributes) of busy ASOs are stored in AtFS archive files.</p>
<p>AtFS maintains two archive files for each line of development, one to hold the standard- and the user defined attributes and the other to hold the data and change notes. These files are stored either in a subdirectory named AtFS or in a explicitly named directory somewhere in your file system. The two archive files are named <br/> Attr/&lt;filename&gt;		(attributes) and <br/> Data/&lt;filename&gt;		(data).</p>
<p>This manual contains a short, exemplary description of the archive structure. All data in AtFS-archives are stored as ASCII-strings. The archives contain keywords and keyletters. These are set in <b>boldface</b> in the following description. Strings of the form <i>&lt;field&gt;</i> describe the purpose of the appropriate field in the archive.</p>
<p>Here's the structure (the attributes file first):</p>
<p> <br/> The Header, ...</p>

<pre><b>^BARHD</b>   &lt;archive_format_version&gt;   &lt;no_of_revisions&gt;   &lt;size_of_data&gt;

... the name ..
<b>^BI</b>   &lt;hostname&gt;   &lt;path&gt;   &lt;name&gt;   &lt;type&gt;   &lt;variant(unused)&gt;

... and the owner ..
<b>^BO</b>   &lt;owner's_name&gt;   &lt;owner's_host&gt;   &lt;owner's_domain&gt;

... followed by some attributes for the busy version ...
<b>^BP</b>   &lt;gen_&gt;   &lt;rev_of_physical_predecessor&gt;
<b>^BL</b>   &lt;locker's_name&gt;   &lt;locker's_host&gt;   &lt;locker's_domain&gt;   &lt;date_of_last_lock_change&gt;

... and the revision list, that contains all standard 
attributes for non-busy versions. ... 
<b>^BR</b>   &lt;generation&gt;   &lt;revision&gt;   &lt;state&gt;   &lt;mode&gt;   &lt;variant(unused)&gt;
	<b>^BA</b>   &lt;author's_name&gt;   &lt;_host&gt;   &lt;_domain&gt;   &lt;locker's_name&gt;   &lt;_host&gt;   &lt;_domain&gt;
	<b>^BT</b>   &lt;date_of_last_modification&gt;   &lt;_last_access&gt;   &lt;_last_status_change&gt;   ...
...   &lt;_saving&gt;   &lt;_locking&gt;
	<b>^BM</b>   &lt;kind_of_representation&gt;   &lt;size_of_file&gt;   &lt;size_of_delta&gt;   ...
			...   &lt;gen_&gt;   &lt;rev_of_phys._successor&gt;   &lt;gen_&gt;   &lt;rev_of_phys._predecessor&gt;
<b>^BR ...</b>
<b>^BR ...</b>

... Now follows the list of lists of user defined attributes
(&quot;-2 -2&quot; indicates the busy version; &quot;@&quot; stands for a null byte). ...
<b>^BUSEG</b>
<b>^BU -2 -2</b>
machine=vax@data=fs@@
<b>^BU</b>   &lt;gen&gt;   &lt;rev&gt;
name=value@@
<b>^BU ...</b>

The structure of the datafile:

Data are represented either by deltas or by complete data-chunks...

<b>^BDATA</b>   &lt;archive_format_version&gt;

<b>^BN</b>   &lt;gen&gt;   &lt;rev&gt;   &lt;size_of_note&gt;
--- empty log message ---

<b>^BD</b>   &lt;gen&gt;   &lt;rev&gt;   &lt;kind_of_representation&gt;   &lt;size_of_data&gt;
A typical delta looks like:
@67723@@@@44@67756@^A14@some text@6635@ and so on.
Deltas are indicated by a &quot;1&quot; at the &quot;kind_of_representation&quot; field.

<b>^BN</b>   &lt;gen&gt;   &lt;rev&gt;   &lt;size_of_note&gt;
This is a log message

<b>^BD</b>   &lt;gen&gt;   &lt;rev&gt;   &lt;kind_of_representation&gt;   &lt;size_of_data&gt;
A &quot;0&quot; at the &quot;kind_of_representation&quot; field indicates that this
version is stored completely.

<b>^BN ...</b>

<b>^BD ...</b></pre> <h2>AUTHOR</h2>
<p>Andreas Lampen, Tech. Univ. Berlin (andy@cs.tu-berlin.de)</p>
