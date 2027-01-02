---
title: "tag2upload(5)"
name: "tag2upload"
section: "5"
letter: "t"
url: "/docs/linux/man/5-tag2upload/"
description: "tag2upload – protocol for uploading to Debian via signed git tag"
---

<p>tag2upload – protocol for uploading to Debian via signed git tag</p> <h2>INTRODUCTION</h2>
<p>tag2upload is a scheme that allows an authorised Debian package maintainer to update a package in the Debian archive, by pushing an appropriate signed git tag.</p>
<p>Typically these tags are created with git-debpush, and interpreted by &quot;dgit-repos-server --tag2upload&quot;.</p>
<p>However, the tags are plain git tags, with small amounts of additional metadata, so they could be made by other tooling.</p>
<p>This document defines the syntax and semantics of the tag.</p> <h2>BASICS</h2>
<p>A signed git tag is an instruction to the tag2upload service if the tag message contains a line looking like this:</p>

<pre> [dgit ... please-upload ...]
</pre>
<p>The tag must be signed by an authorised uploader, for the relevant package. The tagged object must be a git commit. Metadata about the intended operation is obtained from both the tag message and the referenced git tree object.</p> <h2>GIT METADATA</h2>
<p>The git tag's name must be &quot;DISTRO/VERSION&quot;, where VERSION is in the Debian package version number transformed to be valid for git as specified in DEP-14, and DISTRO is the distribution name (the DEP-14 &quot;vendor&quot;, &quot;debian&quot; for Debian).</p>
<p>The email address from git's &quot;tagger&quot; field (ie, the author of the tag, from git's point of view) will be emailed any error reports.</p> <h2>TAG2UPLOAD IN-TAG METADATA</h2>
<p>tag2upload reuses a tag metadata format, and some metadata semantics, from dgit.</p>
<p>Metadata lines are in the form &quot;[dgit ...]&quot;. The brackets must be at the start and end of the line. Inside the brackets, after &quot;dgit&quot;, are space separated metadata items.</p>
<p>Each metadata item is &quot;keyword&quot; or &quot;keyword=value&quot; (splitting on the first &quot;=&quot;). Keywords start with one of the characters &quot;! - + . 0-9 a-z&quot;. Items may not contain whitespace. Any metadata line whose first item starts with a double quote &quot;&quot;&quot; is reserved for future expansion, and the whole line is ignored.</p>
<p>The placement and ordering of metadata items is not relevant, except for the relative ordering of items with the same keyword. A keyword may be repeated iff this is stated in its description. Unknown keywords are ignored (and may be repeated).</p>
<p>So the abstract data model of a whole parsed but not interpeted tag is: map, from keyword, to nonempty sequence of optional values. In Rust-ish syntax, &quot;Map&lt;String, Vec&lt;Option&lt;String&gt;&gt;&gt;&quot;.</p>
<p>Keywords that start with &quot;!&quot; contain information which is critical for correct processing by the tag2upload service; the service will reject tags containing unknown &quot;!&quot; items.</p>
<dl> 
<dt>&quot;please-upload&quot;</dt> 
<dd>Declares that this tag is indeed an instruction to a tag2upload service, to produce and upload a source package based on the commit at which the tag points. <p>The relevant git objects will also be pushed to a canonical server belonging to the targeted distro (in Debian's case, *.dgit.debian.org).</p> </dd> 
<dt>&quot;source=SOURCE&quot; &quot;version=VERSION&quot;</dt> 
<dd>Specifies the name and version of the source package intended to be uploaded, as also appear in the first line of <i>debian/changelog</i>. Duplicating this information in the tag metadata is necessary to ensure certain security properties. <p>The package and version must correspond to <i>debian/control</i>, or it is an error.</p> </dd> 
<dt>&quot;distro=DISTRO&quot;</dt> 
<dd>Specifies an intended distribution, to which the package is to be uploaded. May be repeated. <p>Each tag2upload instance ignores tags which do not mention that instance's DISTRO. So for a tag to be effective, at least one distro= must be present.</p> <p>(Note that DISTRO also appears in the tag name, so uploading to multiple distros necessarily involves several tags, although they may have the same tag message.)</p> </dd> 
<dt>&quot;upstream&quot;=COMMITID &quot;upstream-tag&quot;=TAG</dt> 
<dd>Identifies the upstream source code to be used. <p>This corresponds to the &quot;orig&quot; in the source package. The orig tarball will be generated with &quot;git archive&quot;, as invoked by &quot;git deborig&quot;.</p> <p>Both or neither of these must be supplied. TAG must be fetchable from the same repo as the tag2upload tag, and must resolve to COMMITID, which must be an unabbreviated hash.</p> <p>TAG is required in order to ensure that COMMITID is retrievable. This is because most git repository servers only allow fetching tags and branches, not arbitrary commits.</p> <p>If these are omitted, any necessary orig must already be present in the target source package archive. With &quot;baredebian&quot; quilt modes, this option is mandatory.</p> <p>(This metadata item might be ignored if the git tree specifies a native source package format, or if the targeted archive already contains a suitable orig.)</p> </dd> 
<dt>&quot;!pristine-tar&quot;=COMMITID</dt> 
<dd>Names a commit containing pristine-tar metadata. <p>The commit must contain exactly one primary .id file and one .delta for the current upstream release, and their names must correspond to the name of the orig tarball, with &quot;.id&quot; and &quot;.delta&quot; appended, respectively. They must be regular files.</p> <p>The tag must also contain an &quot;upstream&quot; item, and the tree named in the .id file must be identical to that of the &quot;upstream&quot; commit.</p> <p>The pristine-tar commit may contain a signature file. The signature file name must correspond to the name of the orig tarball, with &quot;.asc&quot; appended. The signature file will then be published together with the orig tarball. The signature file is treated as pure data by the service (so will not be verified or even format checked).</p> <p>If an orig tarball needs to be (re)generated, the service will use pristine-tar, using precisely the metadata in the aforementioned files.</p> <p>The named prstine-tar commit must be reachable from the &quot;pristine-tar&quot; branch in the repository.</p> <p>In addition to the primary orig tarball information, the pristine-tar commit may also contain information for secondary tarballs (&quot;components&quot;), like <b>.orig-comp.tar.gz</b>, along with corresponding &quot;.id&quot; and &quot;.delta&quot;, and possibly &quot;.asc&quot;. In that case the &quot;.id&quot;s, and the tarball contents, must correspond to the relevant parts of the overall <b>upstream</b> tree.</p> <p>tag2upload performs additional checks on orig tarballs:</p> <p>Each tarball's contents must be git-wise identical to the git tree named in the &quot;.id&quot; file. Its contents must be within a single top-level directory, which must not start with a slash or dot. The tarball may also contain empty directories and fifos (which are not tracked by git); objects other than plain files, symlinks, directories, and fifos are forbidden. In the comparison with git timestamps, ownerships, ordinary 0777 permissions other than executability, and ordering, are disregarded, since git does not track those properties. Permissions in the tarball must be a subset of 0777, except that directories may be setgid. Extended attributes (eg, POSIX ACLs) in the tarball are ignored, as they are by tar (by default) and by dpkg-source.</p> <p>The upstream tree implied by assembling all of the generated tarballs must be identical to the tree of the specified &quot;upstream&quot; COMMITID.</p> </dd> 
<dt>&quot;--quilt=QUILT-MODE&quot;</dt> 
<dd>Specifies the git tree format in use, for a &quot;3.0 (quilt)&quot; source package. <p>The semantics are the same as for the identically-named dgit option.</p> <p>If this option is not specified, the default is &quot;quilt=linear&quot; (depending on the distro and configuration).</p> </dd> 
<dt>&quot;--deliberately=...&quot;</dt> 
<dd>The semantics are the same as for the identically-named dgit option. Unused or unknown deliberately options are ignored.</dd> 
<dt>&quot;split&quot;</dt> 
<dd>Instructs the tag2upload service that this upload is to be made in &quot;split git view&quot; mode: <p>When converting from git to a source package, and in order to push and upload, it may be necessary to make changes -- both to tree content and to git history. For example, it may be necessary to apply quilt patches, or to make the git branch fast-forwarding from previous history in the targeted suite.</p> <p>&quot;split&quot; instructs the tag2upload service to make these changes, and push git commits representing these changes to only its canonical target repository. I.e., the suite branch in the canonical target repository may contain additional changes, but these will not be automatically pushed back to a maintainer-owned git repository (eg salsa.debian.org). The git history on the canonical target repository is always descended from the form supplied by the tagger; it can be readily obtained using dgit.</p> <p>Under the current implementation, this metadata item is mandatory, because the service is not capable of doing anything else.</p> </dd>
</dl> <h2>IN-TREE METADATA</h2>
<p>The target suite(s), are obtained from <i>debian/changelog</i>.</p> <h2>CONTENTS OF THE TREE</h2>
<p>The tree must be in the form of an unpacked Debian source package.</p>
<p>For a non-native source package format, the upstream files must correspond to any upstream commit specified, or the orig already present in the archive -- either patched or unpatched, according to the quilt mode.</p>
<p>Mismatches will cause the tag2upload service's processing to fail.</p> <h2>SEMANTICS</h2> <h3>Influences on processing at the tag2upload service</h3>
<p>The tag2upload service's processing of a particular tag is influenced <b>only</b> by:</p>
<dl> 
<dt>git objects whose object ids are quoted in the tag, and git objects they transitively reference by id</dt> 
 
<dt>the distro's ftp archive (e.g. ftp.debian.org)</dt> 
 
<dt>the distro's git deposiotry (e.g. *.dgit.debian.org)</dt> 
<dd>The URL and ref names in the tag2upload tag text are only used as aid to fetching the objects named by objectid.</dd>
</dl> <h3>Meaning of the tag</h3>
<p>The tag, and git objects it references, uniquely determine:</p>
<dl> 
<dt>The canonical source tree</dt> 
<dd>I.e., the patches-applied tree, ready for building with dpkg-buildpackage. (Also known as the &quot;dgit view&quot; tree.) <p>Depending on the quilt mode, this may not be identical to the tagged git tree.</p> <p>The service will make a tag &quot;archive/DISTRO/VERSION&quot; on a commit whose tree is in this canonical form.</p> </dd> 
<dt>The destination distro, suite, source package name, and version</dt> 
<dd>These are directly stated in the tag, or available in the tagged tree. <p>All of the copies of the information must correspond. For example, &quot;Source&quot; in &quot;debian/control&quot; must match &quot;source=&quot; in the tag. Otherwise the tag is incoherent.</p> </dd>
</dl>
<p>The tag does <b>not</b> uniquely determine:</p>
<dl> 
<dt>The precise source package (.dsc) which should be generated</dt> 
<dd>This is because the source package may be influenced by orig tarballs present in the distro's ftp archive.</dd> 
<dt>The precice canonical view git ancestry</dt> 
<dd>The &quot;archive/DISTRO/VERSION&quot; tag will be made on a commit whose tree is uniquely determined by the tag, as noted above. <p>That commit will have the DEP-14 tagged commit as an ancestor.</p> <p>But, with &quot;split&quot; in the tag, the canonical view's other ancestors can depend on the existing contents of both the git depository, and the ftp archive.</p> </dd>
</dl> <h2>REPLAY</h2>
<p>Uploading is intended to be an idempotent process.</p>
<p>Thus, the tag2upload tag is an instruction to upload <i>only if the supplied version is later than the one in the targeted suite</i>.</p>
<p>Old tags, specifying old versions, will be rejected (although replay attempts might generate some error mail to the tagger).</p> <h2>INVOCATION AND QUEUEING</h2>
<p>Normally, arrangements will be made so that the tag2upload service becomes aware of new git tags, in relevant repositories; for example, by means of webhooks.</p>
<p>If this mechanism fails, the tagging user may need to manually provoke the tag2upload service into rescanning the relevant repository.</p> <h2>CREDITS</h2>
<p>tag2upload was designed by Ian Jackson &lt;ijackson@chiark.greenend.org.uk&gt; and Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p> <h2>SEE ALSO</h2>
<p><b>dgit</b>(1), <b>git-debpush</b>(1).</p>
