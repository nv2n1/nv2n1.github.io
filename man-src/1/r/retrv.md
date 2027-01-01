---
title: "retrv(1)"
name: "retrv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-retrv/"
description: "retrv – retrieve a revision of a file"
---

<p>retrv – retrieve a revision of a file</p> <h2>SYNOPSIS</h2>
<p>retrv [ version binding options ] [ options ] files ..</p><dl> 
<dt><i>Options:</i></dt> 
<dd>[ <b>-?cfilq</b> ] [ <b>-help</b> ] [ <b>-copy</b> ] [ <b>-dest</b> <i>path</i> ] [ <b>-fix</b> ] [ <b>-force</b> ] [ <b>-intent</b> <i>message</i> ] [ <b>-lock</b> ] [ <b>-quiet</b> ] [ <b>-stdin</b> ] [ <b>-version</b> ] [ <b>-xpoff</b> ]  </dd> 
<dt><b>vcat</b> [ <i>version binding options</i> ] [ <i>options</i> ] files ..</dt> 
<dd></dd> 
<dt><i>Options:</i></dt> 
<dd>[ <b>-?q</b> ] [ <b>-help</b> ] [ <b>-quiet</b> ] [ <b>-version</b> ] [ <b>-xpoff</b> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>Retrv</b> retrieves a specified, previously saved version of a file from the version object base. The version archive is expected to reside in the AtFS subdirectory. A selected version will by default be retrieved into a file in the directory where it was originally saved. If just a copy of a file version shall be retrieved, this behavior can be overridden with the <b>-dest</b> option. If a busy version is created with the <b>-lock</b> option, it must be created in the directory from where it was saved. This is necessary to maintain the spatial relationship between the busy version and the corresponding history archive, residing in the AtFS subdirectory.</p>
<p>Retrieve tries to be careful if an attempt is made to overwrite an existing busy-version: unless <b>-f (-force)</b> is specified, <b>retrv</b> will ask the caller for permission. If no busy version exists, one is created with the same modes as the formerly saved version. If a busy version exists, its modes are preserved.</p>
<p>If the program is invoked as <b>vcat</b>, the specified version(s) will be printed on standard output. No status change of the object base will occur in this case. <b>vcat</b> behaves similar to the <b><a href="/docs/linux/man/1-cat/">cat</a>(1)</b> command: if just a filename is given, <b>vcat</b> displays the most recent status of the referenced object. If a <i>busy version</i> does exist it will be selected as most recent status. If no busy version exists, <b>vcat</b> displays the most recently saved version.</p> <h2>ATTRIBUTE CITATIONS</h2>
<p>It is possible to cite any of a file-version's attributes within the the body of the version. This can be done by using <i>attribute citation</i> <i>expressions</i>. These expressions have the form &quot;$__attributename$&quot;. Version attributes that are cited within the text of a stored revision are expanded by default. In this case, the citation expression will be substituted by the cited attribute's value. For a list of predefined attribute names, check the vadm(1) manual page.</p>
<p>There are three basic kinds of attribute values: <i>genuine values</i>, <i>reference values</i>, and <i>execution values</i>. <i>Genuine</i> values are simply strings that are assigned to an attribute. <i>Reference</i> values are pointers to files or AtFS-versions whose contents will be substituted in place of an attribute-citation. Reference values are strings that begin with a circumflex-character, typically followed by pathname, e.g. ^/usr/local/lib/std-header[2.4]. <i>Execution</i> values are names of executable programs, whose standard output is substituted in place of an attribute-citation. Execution values are strings that begin with an exclamation-mark character, typically followed by the name of the program, e.g. !/bin/date. Execution values can be used to generate highly dynamic attributes or a primitive form of <i>event-triggers</i>.</p>
<p>When expanding an attribute citation, <b>retrv</b> first looks for an attribute of the mentioned name within the version's set of associated attributes. If no attribute of that name can be found, the environment is searched for a variable of that name. In case the cited attribute exists and has a value, the value is itself searched for attribute-citations that are expanded recursively. If neither an attribute nor an environment variable of the cited name can be found, no substitution takes place and the expression will be left unchanged. The same is true if a referenced object of a reference value does not exist, or an execution value happens to not be executable. Attribute citation expressions are also left unchanged if a revision is retrieved with the <b>-lock</b> option. Expansion of attribute citation within documents can be controlled by the pseudo-attribute citations &quot;$__xpoff$&quot; and &quot;$__xpon$&quot;.</p> <h2>OPTIONS</h2>
<p>For version selection, any <i>version binding option</i>, as described on the vbind(1) manual page, may be given, or a <i>version bind</i> <i>directive</i> may be given in brackets added to the file name.</p>
<p>Additional options are:</p>
<dl> 
<dt><b>-?, -help</b></dt> 
<dd>print brief instructions about using this program.</dd> 
<dt><b>-c, -copy</b></dt> 
<dd>Do not check for equality. Usually, retrv checks whether an existing destination file is identical to the version to be retrieved and suppresses copying in this case. This behaviour is mainly for efficiency reasons and may be disabled by the <i>-c</i> switch.</dd> 
<dt><b>-dest</b><i> path</i></dt> 
<dd>retrieve the specified version from the object base and install a <i>copy</i> it in the directory denoted by <i>path</i>. As this directory may be a long way apart from the directory containing the AtFS archives, this copy of the retrieved version is separated from its history and subsequently <i>unrelated</i> to the object history it came from. Proper object histories require a constant spatial relationship of any busy versions and the corresponding archives. This relationship requires the archives to reside in a subdirectory named <i>AtFS</i>.</dd> 
<dt><b>-fix</b></dt> 
<dd>attempt to reserve the privilege to add a new version to an old <i>generation</i> (insert a new minor revision into an old major revision) within the object history. If successful, the user who issued the command holds a <i>generation lock</i>. There can be only <i>one</i> lock per generation, preventing simultaneous updates of the generation. The generation lock is, by convention, a revision lock (see <b>vadm</b> <b>-lock</b>) attached to the version with the highest version number within a generation.</dd>
</dl> <p>The <b>-fix</b> switch is intended to support concurrency of the main development process and maintenance activities (such as bug fixing) for older releases. When a version is retrieved with the purpose to fix it, it is called the <i>fixpoint</i> version. The fixpoint version accumulates all fixes applied to a baseline version within a generation. One important advantage of this policy is the elimination of the need to create a branch for each fix that must later be merged with the ``mainline'' version, containing previous fixes. So, if <b>retrv</b> is invoked with ``-fix'' it will restore the fixpoint version (the most recent minor revision within the implied generation) rather than the explicitly referenced version. However, <b>retrv</b> issues a warning, if the baseline- and the fixpoint version are not identical.</p>
<p>To insert a fix into an old generation, use the <b>-fix</b> option of the <b>save</b> command. When setting a lock on a generation, the requesting user is prompted for an optional description of the planned changes. The <b>-fix</b> switch is incompatible with <b>-lock</b>.</p> <dl> 
<dt><b>-f, -force</b></dt> 
<dd>force the reinstallation of the specified version as busy version without asking the user, even if a writable (possibly unsaved) busy version exists.</dd> 
<dt><b>-i </b><i>message</i></dt> 
<dd>set <i>message</i> as intent text describing the changes that are intended to be applied to a <i>busy version</i> that is installed by <i>retrv</i>. When <i>message</i> starts with an at sign (@), it is interpreted as filename and the text contained in the file is takes as intent text. If <i>message</i> is ``<b>-</b>'', the change intent is read from standard input. The latter case is identical to specifying the command line switch <i>-stdin</i>. This option requires the <i>-lock</i> switch to be set in order to be effective.</dd> 
<dt><b>-l, -lock</b></dt> 
<dd>attempt to reserve the privilege to add a new version to the main development line of an object history, thus preventing multiple programmers working upon the same object base from interfering with each other by saving concurrent updates. When setting a new lock on an object history, prompt the requesting user for an optional description of the planned changes. The <b>-lock</b> switch is incompatible with <b>-fix</b>.</dd> 
<dt><b>-q, -quiet</b></dt> 
<dd>quiet operation. No messages are printed on standard output. If a current busy version exists, it will not be overwritten by the specified version unless <b>-f</b> is set. This option is useful for batch operation.</dd> 
<dt><b>-stdin</b></dt> 
<dd>force <b>retrv</b> to read the message describing the change intent from stdin rather than fork an editor.</dd> 
<dt><b>-version</b></dt> 
<dd>print version identification for this program.</dd> 
<dt><b>-xpoff</b></dt> 
<dd>Do not expand attribute citations in the restored file.</dd>
</dl> <h2>FILES</h2>
<p>All revisions of documents are retrieved from archive files located in the subdirectory AtFS.</p> <h2>SEE ALSO</h2>
<p>vbind(1), save(1), vadm(1)</p> <h2>BUGS</h2>
<p>Redirection of stdin in conjunction with option <i>-stdin</i> doesn't work.</p> <h2>AUTHOR</h2>
<p>Axel.Mahler@cs.tu-berlin.de</p>
