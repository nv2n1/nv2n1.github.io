---
title: "af_cachefind(3)"
name: "af_cachefind"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_cachefind/"
description: "af_find, af_cachefind, af_initattrs, af_getkey, af_dropkey, af_dropset, af_dropall – AtFS retrieve interface"
---

<p>af_find, af_cachefind, af_initattrs, af_getkey, af_dropkey, af_dropset, af_dropall – AtFS retrieve interface</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
int af_find (Af_attrs *attrbuf, Af_set *resultset)
int af_cachefind (Af_attrs *attrbuf, Af_set *resultset)
int af_initattrs (Af_attrs *attrbuf)
int af_getkey (char *syspath, char *name, char *type, int gen, int rev, Af_key *aso)
int af_dropkey (Af_key *key)
int af_dropset (Af_set *set)
int af_dropall (void)</code></pre><h2>DESCRIPTION</h2>
<p><i>af_find</i> and <i>af_cachefind</i> retrieve ASOs by given attributes. af_find operates on source objects and af_cachefind only on derived objects. The keys of all found ASOs are returned in <i>resultset</i>. The keys returned in resultset are randomly ordered. af_find and af_cachefind expect resultset to be a pointer to an empty set structure. Both functions return the number of found ASOs.</p>
<p>The retrieve arguments are passed in an attribute buffer (<i>attrbuf</i>). Attrbuf should be initialized by <i>af_initattrs</i> before calling af_find (resp. af_cachefind). af_initattrs disables all fields in the attribute buffer. The application may then enable single fields by setting a desired attribute value. The initial settings of the single fields are listed below with the structure of the attribute buffer.</p>
<p>Setting one of the Af_user fields in the attribute buffer to AF_NOUSER causes only ASOs to be selected, where the corresponding user attribute is <i>not</i> set. This makes only sense for <i>af_locker</i>, when the selection of ASOs that are not locked is desired.</p>
<p>On the <i>af_mode</i> field, a bitwise comparison is performed. In this case, all ASOs will be selected that have <i>at least</i> all required mode bits (given in af_mode) set in their mode field. An exact match is not required.</p>
<p>The first two fields in the attribute buffer denote the search space. Generally, the search space for a retrieve operation is a directory. The directory name is given in the <i>af_syspath</i> field in the attribute buffer. If no system path is given, the current directory is searched. The fields <i>af_host</i> in the attribute buffer is ignored in the current implementation.</p>
<p>The structure of the attribute buffer is the following:</p>
<pre>typedef struct {			initial value
	char	af_host[MAXHOSTNAMELEN];	/* hostname (ignored) */	&quot;&quot;
	char	af_syspath[MAXPATHLEN+1];	/* system path */	&quot;&quot;
	char	af_name[MAXNAMLEN+1];	/* filename */	&quot;*&quot;
	char	af_type[MAXTYPLEN];	/* filename extension (type) */	&quot;*&quot;
	int	af_gen;	/* generation number */	-1
	int	af_rev;	/* revision number */	-1
	int	af_state;	/* version state */	-1
	Af_user	af_owner;	/* owner */	{ &quot;&quot;, &quot;&quot;, &quot;&quot; }
	Af_user	af_author;	/* author */	{ &quot;&quot;, &quot;&quot;, &quot;&quot; }
	off_t	af_size;	/* size of file */	-1
	u_short	af_mode;	/* protection */	0
	Af_user	af_locker;	/* locker */	{ &quot;&quot;, &quot;&quot;, &quot;&quot; }
	time_t	af_mtime;	/* date of last modification */	-1
	time_t	af_atime;	/* date of last access */	-1
	time_t	af_ctime;	/* date of last status change*/	-1
	time_t	af_stime;	/* save date */	-1
	time_t	af_ltime;	/* date of last lock change */	-1
	char	*af_udattrs[AF_MAXUDAS];	/* user defined attributes */
} Af_attrs;</pre>
<p>It is possible to pass a list of user defined attributes as retrieve arguments. The list of pointers <i>af_udattrs</i> in the attribute buffer can be filled with strings of the form name[=value]. The list must be terminated by a nil pointer.</p>
<p>The user defined attributes are interpreted in the following way:</p>
<dl> 
<dt><i>empty list</i> (first entry is a nil pointer)</dt> 
<dd>matches every ASO.</dd> 
<dt><i>&quot;&quot;</i> (first entry is an empty string)</dt> 
<dd>matches every ASO that has <b>no</b> user defined attributes.</dd> 
<dt><i>name</i>[<i>=</i>]</dt> 
<dd>matches, if a user defined attribute with the given name is present.</dd> 
<dt><i>name=value</i></dt> 
<dd>matches all ASOs that have a corresponding user defined attribute, that has at least the given value.</dd>
</dl>
<p><i>af_getkey</i> builds up an object key by a combination of attributes (pathname, name, type, generation number, revision number and variant name) uniquely identifying a source ASO. Upon successful completion, the found object key is returned in the buffer <i>key</i>. Instead of explicit version numbers, you can pass the pseudo-numbers AF_BUSYVERS, AF_FIRSTVERS or AF_LASTVERS to af_getkey. af_getkey works only on source objects. The call</p>

<p><b>af_getkey (&quot;&quot;, &quot;otto&quot;, &quot;c&quot;, AF_BUSYVERS, AF_BUSYVERS, key)</b></p>
<p>leads to the key of the file (busy version) named otto.c in the current directory.</p>

<p><b>af_getkey (&quot;&quot;, &quot;otto&quot;, &quot;c&quot;, AF_LASTVERS, AF_LASTVERS, key)</b></p>
<p>delivers the last saved version (if present) of the history of otto.c.</p>
<p>After having retrieved a key or a set of keys, the data for the corresponding object version(s) remains cached in memory as long as the application does not explicitly give the key back. The function <i>af_dropkey</i> gives a key back and releases the object version. A retrieved set of keys has to be given back by use of <i>af_dropset</i>. <i>af_dropall</i> sets all reference counters for cached object versions to zero, that means, it gives all formerly retrieved keys and sets back.</p> <h2>DIAGNOSTICS</h2>
<p>af_find returns the number of found ASOs. Upon error, -1 is returned and <i>af_errno</i> is set to the corresponding error number.</p>
