---
title: "vattr(1)"
name: "vattr"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vattr/"
description: "vadm – manipulate and administer version object base"
---

<p>vadm – manipulate and administer version object base</p> <h2>SYNOPSIS</h2>
<p>vadm [ version binding options ] [ options ] [ action ] name..</p><dl> 
<dt><i>Options:</i></dt> 
<dd>[ <b>-?fq</b> ] [ <b>-cache</b> ] [ <b>-force</b> ] [ <b>-help</b> ] [ <b>-nomail</b> ] [ <b>-quiet</b> ] [ <b>-stdin</b> ] [ <b>-version</b> ]</dd> 
<dt><i>Actions:</i></dt> 
<dd>[ <b>-alias</b> <i>version alias name</i> ] [ <b>-attr</b> <i>attribute</i> ] [ <b>-chaut</b> <i>user</i> ] [ <b>-chmod</b> <i>protection</i> ] [ <b>-chown</b> <i>user</i> ] [ <b>-delattr</b> <i>attribute name</i> ] [ <b>-d</b> (or <b>-delete</b>) ] [ <b>-l</b> (or <b>-lock</b>) [<i>version binding</i>] ] [ <b>-newgen</b> ] [ <b>-promote</b> ] [ <b>-set</b> <i>description</i> | <i>note</i> | <i>intent</i> ] [ <b>-setc</b> <i>comment leader</i> ] [ <b>-unlock</b> [<i>version binding</i>] ] [ <b>-unpromote</b> ]</dd> 
<dt><b>vattr</b> [ <i>version binding options</i> ] attribute name..</dt> 
<dd></dd> 
<dt><b>vrm</b> [ <i>version binding options</i> ] name..</dt> 
<dd></dd> 
<dt><b>sbmt</b> [ <i>version binding options</i> ] name..</dt> 
<dd></dd> 
<dt><b>publ</b> [ <i>version binding options</i> ] name..</dt> 
<dd></dd> 
<dt><b>accs</b> [ <i>version binding options</i> ] name..</dt> 
<dd></dd> 
<dt><b>frze</b> [ <i>version binding options</i> ] name..</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>vadm</b> is a general purpose command to perform all sorts of actions upon parts of an AtFS object repository. It can be used to lock or unlock an AtFS object for modification, to delete a particular object instance, to associate symbolic (alias) names with version objects, to promote or unpromote certain version objects from one status to another, to modify an objects access permissions, to set or modify a descriptive entry of particular version objects, to set or modify an eventual change intention, and to set or unset various object attributes such as the author or any user defined attributes.</p>
<p><b>vattr</b> and <b>vrm</b> are short forms for <i>vadm -attr</i> and <i>vadm -delete</i>. See the descriptions of the <i>-attr</i> and the <i>-delete</i> options for details.</p>
<p><b>sbmt</b>, <b>publ</b>, <b>accs</b>, and <b>frze</b> are alternate program names for <b>vadm</b> that represent <i>status-change</i> operations for version objects. See the description of option <b>-promote</b> for details.</p>
<p>The typical command invocation is supplemented by one or more <i>command options</i>, <i>version binding options </i> defining the versions to be acted upon, an <i>action specifier</i> indicating the sort of action to be performed, and a set of <i>object</i> <i>names</i> defining the initial subset of the object base that's going to be manipulated.</p>
<p>Object names may be given in <i>bound version notation</i>, i.e. a notation that identifies a particular version of an object (e.g. mkattr.c[2.4]<i>). It is also possible to use a previously assigned</i> <i></i><i>symbolic name</i><i> rather than a numerical</i> <i>version identification (e.g. mkattr.c[tools-V4R3]</i><i>). Make sure</i> <i>to escape the bracket-symbols when using </i><b><a href="/docs/linux/man/1-csh/">csh</a>(1)</b><i> or </i><b><a href="/docs/linux/man/1-tcsh/">tcsh</a>(1)</b><i></i> <i>because they have meaning to these shells.</i></p> <h2>OPTIONS</h2>
<p>For version selection, any <i>version binding option</i>, as described on the vbind(1) manual page, may be given, or a <i>version bind</i> <i>directive</i> may be given in brackets added to the file name.</p>
<dl> 
<dt><b>-?, -help</b></dt> 
<dd>print brief instructions about using <b>vadm</b></dd> 
<dt><b>-cache</b></dt> 
<dd>apply the requested operation to objects residing in the <i>derived</i> <i>object cache</i>. The set of actions that may be performed on binary pool objects is limited.</dd> 
<dt><b>-f, -force</b></dt> 
<dd>don't ask for confirmation when deleting versions from a history.</dd> 
<dt><b>-nomail</b></dt> 
<dd>Suppress the notification mail to the user who holds the lock on a history when breaking this lock (<i>-unlock</i> option).</dd> 
<dt><b>-q, -quiet</b></dt> 
<dd>suppress any prompts, informal messages and user dialogues. Default values are assumed for everything that might otherwise be inquired interactively. This option is useful for batch operation.</dd> 
<dt><b>-stdin</b></dt> 
<dd>forces <b>vadm</b> to read a descriptive text, note or intent from standard input if action <b>-set</b> is selected. The note is used for <i>all</i> specified AtFS objects. Otherwise your favorite editor (taken from the EDITOR environment variable) is invoked.</dd> 
<dt><b>-version</b></dt> 
<dd>print version information about the <b>vadm</b> program itself. No action will be performed on the database.</dd>
</dl>
<p><b>vadm</b> will perform all of its operations upon a specified set of AtFS version objects. In case no such set is specified, the operation will be applied to the most recently saved versions of the named object(s).</p> <h2>ACTIONS</h2>
<p>The kind of action to be performed upon a specified set of AtFS objects is indicated by a keyword. The following actions are defined:</p>
<dl> 
<dt><b>-alias</b> <i>version alias name</i></dt> 
<dd>assigns the <i>version alias name</i> to the specified version. The name works as an alias for the version number, so it must be different from any other symbolic name assigned to any version object in a particular object history. It is, however, possible to assign the same symbolic name to version objects in <i>different object histories</i>. An object history is usually denoted by a name, similarly to a files name. <p>The use of alias names is a simple but effective way to associate component members of a <i>system configuration</i>. Typical symbolic names will look something like <i>Mysystem_Release_4.22</i>, indicating that version objects with this name are part of release 4.22 of the system in question.</p> </dd> 
<dt><b>-attr</b> <i>attrname</i></dt> 
<dd>Return rthe value of the named attribute. This may be a <i>standard</i> <i>attribute</i> or a <i>user defined attribute</i>. Check the list below for a complete list of standard attribute names.</dd> 
<dt><b>-attr</b> <i>attrname</i>[<i>+</i>|<i>-</i>]=[<i>@</i>|<i>^</i>|<i>!</i>|<i>*</i>]<i>value</i></dt> 
<dd>defines a <i>user defined attribute</i> with name <i>attrname</i> and sets it to the value <i>value</i> for all specified version objects. This option may also be used to set the value of certain <i>standard</i> <i>attributes</i> (see list below). If <i>attrname</i> is followed by a single equal-symbol, the respective value of the object is set (or reset) to the specified value. Any previous values will be overwritten. If <i>attrname</i> is immediately followed by the symbols ``plus-equal'' (+=<i>), the</i> <i>specified attribute value will be appended to the current value of the</i> <i>referenced attribute. Accordingly, ``minus-equal'' (-=</i>) should remove the specified value from the given attribute. In the current implementation, removal of single values is not supported. <p>There are four basic kinds of user defined attribute values: <i>genuine values</i>, <i>reference values</i>, <i>execution values</i>, and <i>pointer</i> <i>values</i>. The kind of an attribute value is determined when it is set. If the first character of <i>value</i> is an at character (@), the rest of <i>value</i> is taken to be the <i>name of a file</i> the contents of which will be taken as the value of the attribute. This substitution takes place immediately, i.e. the attribute has a genuine value. If the filename is specified as ``-'', the attributes value will be read from standard input. If the first character is a circumflex character (^), the rest of <i>value</i> is interpreted as the name of a file whose contents will be substituted for the attribute when it is cited. If the first character of <i>value</i> is an exclamation mark character (!), the rest of <i>value</i> is interpreted as the <i>name of a program</i> whose standard output will be substituted for the attribute when it is cited. Execution values can be used to generate highly dynamic attributes or even a primitive form of event triggers. An asterisk (*) as first character of <i>value</i> indicates a pointer to another version. In this case, the remainder of value must be a valid bound filename.</p> <p>User defined attributes may be of arbitrary length. Any sequence of ASCII characters - with the exception of \01 (control-A) - is allowed to make up an attribute value. If <i>attrname</i> was already set to some value, the previous value will be replaced by the newly specified one.</p> </dd> 
<dt><b>-attr</b> <i>@attrfile</i></dt> 
<dd>With a <i>@filename</i> argument, the <i>-attr</i> option reads names and values of user defined attributes from the named file Each entry (each line) in the attribute file must have a format as described above. The files last character must be a newline character.</dd> 
<dt><b>-chaut</b> <i>user</i></dt> 
<dd>sets <i>user</i> the author of a particular revision. Normally, the author of a revision is considered the user who saved that revision. However, as certain permissions are tied to the author attribute of a revision, circumstances may occur that make it necessary to change the author.</dd> 
<dt><b>-chmod</b> <i>protection</i></dt> 
<dd>changes the access permission code of the specified version objects to the supplied three-octal-digit <i>protection</i>. Currently, the access permissions are centered around UNIX' notions of <i>owner, group,</i> and <i>world</i> access as well as the access categories <i>read, write,</i> and <i>execute</i>. These permissions are inherited upon <b>save</b> from the permissions of the file representing the <i>busy object</i> of an AtFS history. See <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2) for details.</dd> 
<dt><b>-chown</b> <i>user</i></dt> 
<dd>sets <i>user</i> the owner of an entire object history. This option is not supported on BSD type systems, as only the superuser may change the owner of a file.</dd> 
<dt><b>-delattr</b> <i>attrname</i></dt> 
<dd>deletes the user defined attribute <i>attrname</i> from the set of attributes associated with the specified version objects.</dd> 
<dt><b>-d, -delete</b></dt> 
<dd>removes the specified version objects from the object base, provided the objects' status is <i>saved</i>. Any other status indicates that some kind of project interaction concerning this object might be in progress. If the programmer wants to delete such a version object anyway, he has to <b>-unpromote</b> the respective objects status to <i>saved</i> before it can actually be deleted.</dd> 
<dt><b>-l, -lock</b> [<i>version binding</i>]</dt> 
<dd>tries to reserve the privilege to add a new version to an objects history, thus preventing multiple programmers working upon the same object base from interfering with each other by saving concurrent updates. If the locking operation succeeds, write permission is given for the corresponding files in the development directory. When setting a new lock on an object history, the requesting user is prompted for an optional description of the planned changes. <p>In order to lock an object history successfully, the history must not be locked by any other programmer, and the programmer requesting the lock must have write permission on the AtFS subdirectory hosting the object base.</p> <p>As ShapeTools allows locking of single generations within a history, <i>-lock</i> optionally expects an argument denoting a generation. Default is the most recent generation. The argument may be a generation number (e.g. <i>2</i>), a version number (e.g. <i>1.4</i>), or a version alias (e.g. <i>release-4.7</i>).</p> </dd> 
<dt><b>-newgen</b></dt> 
<dd>opens a new generation by duplicating the identified version. The version must be locked. Any existing busy versions are ignored by this action. If no version binding is specified, the last saved version is taken by default.</dd> 
<dt><b>-promote</b></dt> 
<dd>assigns the next-better value to the specified objects' <i>state</i> attribute. There are six states that an object instance can be in: <i>busy, saved,</i> <i>proposed, published, accessed, </i>and<i> frozen</i>. Version states are intended to relate to visibility and operational restrictions (see for example <b>-delete</b>) within a complex project environment. <p>Due to the current lack of project library support, the version states have very little actual functionality. Implemented to its full extent, certain state transitions may only be triggered by appropriately authorized users. The transitions <i>busy→saved</i> and <i>saved→proposed</i> will be triggered by regular programmers, whereas the remaining transitions have to be initiated by the <i>project</i> <i>administrator</i>.</p> <p>Each transition corresponds to a specific action or interaction within a general software project communication scheme. As these actions/interactions will be functionally supported by the project support system currently under development, the explicit manipulation of object states will no longer be necessary (except, perhaps for manual adjusting of ill situations).</p> <p>The following actions relate to the state transitions: <br/> <i>save</i> (<i>busy→saved</i>, performed by programmer) <br/> <i>sbmt</i> (<i>saved→proposed</i>, performed by programmer) <br/> <i>accpt</i> (<i>proposed→published</i>, performed by project administrator) <br/> <i>accs</i> (<i>published→accessed</i>, performed by any project member) <br/> <i>release</i> (<i>accessed→frozen</i>, performed by project administrator)</p> <p>A different interface to the status control facilities of <b>vadm</b> is provided by the program aliases <b>sbmt</b>, <b>publ</b>, <b>accs</b>, and <b>frze</b>. These commands correspond to conceptual project interactions like <i>submit</i>, <i>publish</i>, <i>access</i>, and <i>freeze</i>.</p> <p><i>Submit</i> is the operation performed by a team programmer when a work result (such as a completed change request) is proposed for inclusion into the official system configuration. The associated status is <i>proposed</i>.</p> <p><i>Publish</i> is an operation that is typically performed by members of the quality assurance group, when a work result, as proposed by a team programmer is approved and thus included into the current official system configuration. The associated status is <i>published</i>.</p> <p><i>Access</i> is an operation that is performed during configuration identification, when component versions of a (sub-)product are incorporated into some other (partial) (sub-)system configuration. The associated status is <i>accessed</i>.</p> <p><i>Freeze</i> is an operation that is performed during configuration identification, when a global release of the entire system configuration is established. The associated status is <i>frozen</i></p> </dd> 
<dt><b>-set </b>[<i>description </i>| <i>note</i> | <i>intent</i>]</dt> 
<dd>allows to set or modify the <i>descriptive text</i> for an AtFS history object (i.e. an entire version history), the <i>note</i> usually describing the differences of a version object with respect to its preceding version, or an entry describing a planned change. (Re-) setting the change intention may be appropriate, if a previously set change intent has been consumed by a <b>sbmt</b> command that retained the lock on an object history. <p><b>vadm</b> will check the callers environment for the <i>EDITOR</i> variable and invoke the program identified therein. If the <i>EDITOR</i> variable is not set, the systems default editor will be activated. The user may write an arbitrary length descriptive or note entry using the editor. When the user leaves the editor, the resulting text is stored with the object history or the specified version objects.</p> </dd> 
<dt><b>-setc</b><i> comment_string</i><b></b></dt> 
<dd>sets <i>commentstring</i> as the (sequence of) character(s) that opens a comment line within the formalism of the document. This comment_string will be prepended to the lines of the log history when the $__log$<i> attribute is expanded within the text of a revision.</i></dd> 
<dt><b>-unlock</b></dt> 
<dd>gives up the previously reserved privilege to update the history of an AtFS object and clears the write-permission for the corresponding files. <b>-unlock</b> may be used by the <i>owner</i> of an object history to <i>break a lock</i> previously set by any programmer. This option is useful to resolve deadlock situations resulting from careless use of <b>-lock</b>, or exceptional circumstances that require immediate updating of an object history, even if the lock holder is not present. The previous owner of a broken lock is notified by a mail message. Under some circumstances mail-notifications upon broken locks can be annoying (e.g. when a development tree has been moved to another system or domain with locked busy-versions; in this case the owner must break the locks to check the busy-versions back into the version archives at the new site). To avoid this effect, the switch <b>-nomail</b> can be used to suppress mail notification. <br/> An eventually expressed change intention (see <b>-lock</b>) will be cleared. <p>Technically, the owner of an objects history is the owner of the AtFS subdirectory hosting the object base.</p> </dd> 
<dt><b>-unpromote</b></dt> 
<dd>reverses a state transition carried out through a prior <b>-promote</b>. The same remarks about functional embedding (and thus <i>hiding</i> the state transitions) of state transitions made for <b>-promote</b> hold for <b>-unpromote</b>.</dd>
</dl> <h2>PREDEFINED ATTRIBUTE NAMES</h2>
<pre><b>Name	Meaning	Value	Remarks</b>

alias	version alias names	list of alias names, like	1,3
		``vadm-4.2pre7'' or ``ShapeTools-1.4''

atime	time of last access	e.g. ``Tue Jan 14 18:47:06 1992''	3

author	user who saved a version	user@do.ma.in (domain name does	1,3
		usually not include the hostname)

cachekey	unique key for cached versions	compound numeric built from	3
		creation date, process id, and a serial
		number e.g. ``740148430.18469.6''

clead	comment line leader symbol	dependent on file type	1
		e.g. ``# '' for Shapefiles

ctime	time of last status change	as <i>atime</i>

Description	descriptive text for module	multi line text	2

dsize	size of delta to previous	numeric
	version in bytes

generation	major revision number	numeric	1,3

Header	RCS-style version header	text

Intent	change intent	multi line text	2

host	name of current host	e.g. ``avalanche''	3

Log	cumulative descriptive entries	multi line text
	of all versions from the first
	up to this one

lock/locker	user who locks a history	as <i>author</i>	3

ltime	time of last lock transaction	as <i>atime</i>	3

mode	access pprotection	e.g. ``-rw-r--r--''	1

mtime	time of last modification	as <i>atime</i>	3

name	name part of an object identifier	e.g. ``foo'' for ``foo.c''	3

note	short note describing the	multi line text	1, 2
	changes in this version

owner	user who owns the repository in	as <i>author</i>	1,3
	which this version is archived

pred	bound version identifier of	e.g. ``foo.c[3.22]'' or ``n/a''
	preceding version

revision	minor revision number	numeric	1,3

rtime	last time when history was locked	as <i>atime</i>

self	bound version identifier for	e.g. ``foo.c[3.23]''
	this version

selfpath	bound version identifier for	e.g. ``/usr/proj/sample/foo.c[3.23]''
	this version including path

size	size of the version in bytes	numeric	3

state/status	version status	symbolic integers (busy,	1,3
		saved, proposed, published,
		accessed, and frozen)

stime	time when the version was saved	as <i>atime</i>	3

succ	bound version identifier of	as <i>pred</i>
	successive version

syspath	pathname part of an object	e.g. ``/usr/proj/sample''	3
	identifier	for ``/usr/proj/sample/foo.c''

type	suffix part of an object	e.g. ``c'' for ``foo.c''	3
	identifier

unixname	UNIX file name of this version	e.g. ``foo.c''

unixpath	UNIX file name of this version	e.g. ``/usr/proj/sample/foo.c''
	including path

version	compound version number	e.g. ``3.22''	1,3
	consisting of generation
	and revision number

vtime	version time, modification time	as <i>atime</i> 
	for busy versions od save time
	for saved/cached versions

xpoff	pseudo attribute that turns	none
	off subsequent attribute
	expansions

xpon	pseudo attribute that turns	none
	subsequent attribute 
	expansion on

1 - may be modified by <i>vadm -attr name=value</i>.
2 - may be modified by <i>vadm -set &lt;type&gt;</i>.
3 - recognized by <i>attr*</i> predicates in version bind rules (see bindrules(7)).</pre> <h2>ENVIRONMENT</h2>
<p>EDITOR</p> <h2>SEE ALSO</h2>
<p>save(1), retrv(1), vl(1), vbind(1)</p> <h2>AUTHORS</h2>
<p>Uli.Pralle@cs.tu-berlin.de, Axel.Mahler@cs.tu-berlin.de, Andreas.Lampen@cs.tu-berlin.de</p>
