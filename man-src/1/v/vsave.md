---
title: "vsave(1)"
name: "vsave"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vsave/"
description: "save – save revision of a file"
---

<p>save – save revision of a file</p> <h2>SYNOPSIS</h2>
<p>save [ version binding options ] [ options ] files .. Save [ version binding options ] [ options ] files ..</p><dl> 
<dt><i>Options:</i></dt> 
<dd>[ <b>-?fglq</b> ] [ <b>-help</b> ] [ <b>-a</b> (or <b>-alias</b>) <i>version alias</i> ] [ <b>-delta</b> ] [ <b>-force</b> ] [ <b>-fix</b> <i>generation</i> | <i>alias</i> | <i>date</i> ] [ <b>-newgen</b> ] [ <b>-lock</b> ] [ <b>-m</b> (or <b>-logmsg</b>) <i>message</i> ] [ <b>-n</b> (or <b>-setvnum</b>) <i>version number</i> ] [ <b>-nodelta</b> ] [ <b>-quiet</b> ] [ <b>-setattrs</b> <i>filename</i> ] [ <b>-stdin</b> ] [ <b>-version</b> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>save</b> takes a snapshot of the current state of the specified files, stores them into corresponding archive files and assigns unique <i>version numbers</i> to the created versions. The original files will by default be removed and unlocked in order to support a cooperative style of teamwork. Versions of files can be restored as regular files with the <b>retrv</b> command. Versions in archives are inalterable.</p>
<p>An archive will be created the first time a file is saved in a subdirectory named <i>AtFS</i>. The AtFS subdirectory must be present. When an archive is created, save asks for a short description of the saved documents purpose. If a subsequent version is saved, the user is prompted for a comment describing the modifications. The <b>save</b> command requires that the version history of a file that shall be saved is <i>locked</i> by the user issuing the command. This is to prevent different developers from applying concurrent updates to the same file and thereby invalidating the other developers' modifications. The only exception from this rule is the first time a file is saved, which means that an archive has yet to be created. For more details on locking, see the ShapeTools Tutorial, <b>retrv(1)</b>, and <b>vadm(1)</b>.</p>
<p>The <b>save</b> program assigns unique version ids to each evolving revision of a file. The version id is a pair of integers separated by a dot, identifying the major and minor revision (<i>&lt;generation&gt;.&lt;revision&gt;</i>) of a version. Subsequent invocations of <b>save</b> increase the minor revision number, starting with version 1.0. The generation number is increased by invocations of <b>Save</b> (see below). There is no support for explicit branching. The version control toolkit rather encourages a linear model of version evolution. Instead of branching, <b>save</b> allows to <i>insert</i> new versions into old generations (see description of <b>-fix</b>). This allows, for example, to fix bugs in major revision N (version numbers <i>N.x</i>) which may be the currently operational release while development proceeds in generation N+1 (or N+n if you like).</p>
<p>Before a file is saved it will be checked whether it has actually changed with respect to the previously saved version. If the file hasn't changed, the user will be asked if it should be saved anyway. The command line option <b>-f</b> (or <b>-force</b>) overrides the prompting.</p>
<p>The version control system supports a built-in basic status model for versions. The version status is intended to express different levels of quality, and aims at providing basic project management functionality. State attributes of software objects can help to describe an object's current meaning in the development process (e.g. <i>tested</i>, <i>incompletely implemented</i>, <i>submitted for</i> <i>evaluation</i>, or <i>shipped to customer</i>).</p>
<p>A newly created version will by default be assigned the state <i>saved</i>. This status marks the lowest level of quality, suggesting that the version is just saved for possible later retrieval but may be inconsistent. Versions that meet higher quality standards (or are part of a release) should be marked by appropriate status (see <b>vadm</b> <b>-promote</b>, <b>sbmt</b>, or <b>publ</b>).</p>
<p>If the program is invoked as <b>Save</b> (that is with capital-S) a new major revision (<i>generation</i>) of the document history is created - provided the programmer issuing the command has the permission to do this. This option is intended to support a development model where maintenance of an operational release can be performed parallel to <b>the development of the next release (see </b><b>-fix</b><b>).</b></p> <h2>OPTIONS</h2>
<p>For version selection, any <i>version binding option</i>, as described on the vbind(1) manual page, may be given. <i>Version bind</i> <i>directives</i> in brackets added to the filename are interpreted different to vbind(1). A version number following the name will be treated as if the <i>-n (-setvnum)</i> option was given with this version number as argument. Any other string in brackets will be taken as alias name (see <i>-alias</i> option).</p>
<dl> 
<dt><b>-?, -help</b></dt> 
<dd>print short information about usage of this command.</dd> 
<dt><b>-a, -alias</b> <i>version alias</i></dt> 
<dd>assign a version alias (a symbolic name) to the new version. In more detail, an attribute <i>__SymbolicName__</i> is set to the value specified in <i>version alias</i>. The specified alias name must not be assigned to any other version within the same version history. Alternatively to the -a option, the version alias may be given in brackets following the name of the file to be saved. Check the description of the -n option for an example of this notation.</dd> 
<dt><b>-delta</b></dt> 
<dd>Create delta for internal storage. This is the default.</dd> 
<dt><b>-f, -force</b></dt> 
<dd>force a revision deposit (i.e. without asking), even if the busy version hasn't changed since the last time it was saved.</dd> 
<dt><b>-fix</b> <i>generation</i> | <i>alias</i> | <i>date</i></dt> 
<dd>append a new version after the most recent version within the referenced major revision level. The major revision level (called ``generation'') is either referenced <i>explicitly</i>, by specifying a number, or <i>implicitly</i>, by specifying a version alias (e.g. a release name) or a date. The latter form is particularly useful for saving a fix that extends over more than one object.</dd>
</dl> <p>This option is intended to support maintenance of older releases while development proceeds at the logical end of the version chain. In order to insert a (fixed) version into an old generation, one must have a lock on the most recent version of that generation (<i>generation lock</i>). This lock must be set with the <b>vadm</b> command. The <b>-fix</b> option is incompatible with <b>-setvnum</b>, <b>-newgen</b> and the <b>Save</b> command option.</p> <dl> 
<dt><b>-g, -newgen</b></dt> 
<dd>create a major revision of the document. Major revisions are indicated by the first number in the version-id (<i>generation</i>). Only the archive administrator is allowed to create major revisions. The archive administrator is the user who owns the AtFS subdirectory where the version archives reside. Use of this switch is identical to calling the program as <b>Save</b>.</dd> 
<dt><b>-l, -lock</b></dt> 
<dd>Keep the lock on the version history. The saved files will not be removed.</dd> 
<dt><b>-m, -logmsg</b> <i>message</i></dt> 
<dd>set <i>message</i> as descriptive note for all document versions that result from the invocation of <b>save</b>. When <i>message</i> starts with an at sign (@), it is interpreted as filename and the text contained in the file is set as descriptive note for all document versions that result from the invocation of <b>save</b>.</dd> 
<dt><b>-n, -setvnum</b> <i>version number</i></dt> 
<dd>set the version number of the newly created revision to <i>version</i>. The <i>version</i> must be given in the format <i>&lt;generation&gt;.&lt;revision&gt;</i> where <i>generation</i> and <i>revision</i> are integers. Example: <p>save -setvnum 4.3 mkattr.c<i></i></p> <p>The specified <i>version</i> must be greater than the highest previously assigned version number in a given object history. Only the archive administrator may set version numbers directly. The archive administrator is the user who owns the AtFS subdirectory where the version archives reside. <b>-setvnum</b> is useful for keeping consistent version numbering across related, physically different object repositories, or for converting archive formats of other revision control systems to this toolkit (see: <b>rcs2atfs</b>). Alternatively to the -n option, the version number may be given in brackets following the name of the file to be saved. The command</p> <p>save mkattr.c[4.3]<b></b></p> <p>is interpreted the same way as the example above.</p> </dd>
</dl><dl> 
<dt><b>-nodelta</b></dt> 
<dd>Suppress delta generation</dd> 
<dt><b>-q, -quiet</b></dt> 
<dd>quiet operation. No messages are printed on standard output. If the busy version is unchanged, it will not be saved unless <b>-f</b> is set. The user will not be prompted for a descriptive note. If no message or note is supplied with the command line (see options <b>-m</b> and <b>-t</b>) the log will remain empty. This option is useful for batch operation.</dd> 
<dt><b>-setattrs</b> <i>filename</i></dt> 
<dd>read names and values of user defined attributes from the file <i>filename</i>. The entries in the attribute file must have either of the formats <i>NAME=VALUE</i> or <i>NAME+=VALUE</i>. <i>NAME</i> must be an alphanumeric string (no spaces) immediately followed by the assignment operator. The value may be an arbitrary ASCII string with the exception of control-A and newline characters. There is exactly one attribute definition per line. The file's last character must be a newline character.</dd>
</dl> <p>If the first format (single equal symbol) is used, previously assigned values of user defined attributes are <i>reset</i> with the values defined in the attribute file. The second format (``plus equal'') allows to append additional values to an already existing attribute. If no attribute of a given name exists, it will be created.</p>
<p>This way to attach attributes was introduced to allow quick automatic attachment of a large number of attributes to version objects. This interface to the attribute setting facility is mainly intended for tools that invoke <b>save</b>.</p>
<p>If the <b>-setattrs</b> option is omitted, <b>save</b> searches the environment for a variable <i>SVATTRS</i>. If this variable is absent, no user defined attributes will be assigned to the evolving versions.</p> <dl> 
<dt><b>-stdin</b></dt> 
<dd>force <b>save</b> to read a descriptive note from stdin instead of forking an editor. A previously set intent-message is printed.</dd> 
<dt><b>-version</b></dt> 
<dd>print the version of the program itself.</dd>
</dl> <h2>FILES</h2>
<p>All revisions of documents are stored in archive files in the subdirectory AtFS.</p> <h2>BUGS</h2>
<p>With the <i>-g (-newgen)</i> option given and an unchanged busy version, save ignores the users answer to the question, if the busy version should be saved anyway. It always assumes a positive answer and goes on with its saving procedure. You can avoid saving by interrupting (Ctrl-C) save during the next question if the unmodified version should be commented anyway.</p> <h2>SEE ALSO</h2>
<p>retrv(1), vbind(1)</p> <h2>AUTHOR</h2>
<p>Axel.Mahler@cs.tu-berlin.de and Andreas.Lampen@cs.tu-berlin.de</p>
