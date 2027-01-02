---
title: "repo-manifest(1)"
name: "repo-manifest"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-manifest/"
description: "repo – repo manifest – manual page for repo manifest"
---

<p>repo – repo manifest - manual page for repo manifest</p> <h2>SYNOPSIS</h2>
<pre><code>repo manifest [-o {-|NAME.xml}] [-m MANIFEST.xml] [-r]</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Manifest inspection utility</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-r</b>, <b>--revision-as-HEAD</b></dt> 
<dd>save revisions as current HEAD</dd> 
<dt><b>-m</b> NAME.xml, <b>--manifest-name</b>=<i>NAME</i>.xml</dt> 
<dd>temporary manifest to use for this sync</dd> 
<dt><b>--suppress-upstream-revision</b></dt> 
<dd>if in <b>-r</b> mode, do not write the upstream field (only of use if the branch names for a sha1 manifest are sensitive)</dd> 
<dt><b>--suppress-dest-branch</b></dt> 
<dd>if in <b>-r</b> mode, do not write the dest-branch field (only of use if the branch names for a sha1 manifest are sensitive)</dd> 
<dt><b>--format</b>=<i>FORMAT</i></dt> 
<dd>output format: xml, json (default: xml)</dd> 
<dt><b>--pretty</b></dt> 
<dd>format output for humans to read</dd> 
<dt><b>--no-local-manifests</b></dt> 
<dd>ignore local manifests</dd> 
<dt><b>-o</b> -|NAME.xml, <b>--output-file</b>=<i>-</i>|NAME.xml</dt> 
<dd>file to save the manifest to. (Filename prefix for multi-tree.)</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd>
</dl> <h3>Multi-manifest options:</h3>
<dl> 
<dt><b>--outer-manifest</b></dt> 
<dd>operate starting at the outermost manifest</dd> 
<dt><b>--no-outer-manifest</b></dt> 
<dd>do not operate on outer manifests</dd> 
<dt><b>--this-manifest-only</b></dt> 
<dd>only operate on this (sub)manifest</dd> 
<dt><b>--no-this-manifest-only</b>, <b>--all-manifests</b></dt> 
<dd>operate on this manifest and its submanifests</dd>
</dl>
<p>Run `repo help manifest` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>With the <b>-o</b> option, exports the current manifest for inspection. The manifest and (if present) local_manifests/ are combined together to produce a single manifest file. This file can be stored in a Git repository for use during future 'repo init' invocations.</p>
<p>The <b>-r</b> option can be used to generate a manifest file with project revisions set to the current commit hash. These are known as &quot;revision locked manifests&quot;, as they don't follow a particular branch. In this case, the 'upstream' attribute is set to the ref we were on when the manifest was generated. The 'dest-branch' attribute is set to indicate the remote ref to push changes to via 'repo upload'.</p>
<p>Multiple output formats are supported via <b>--format</b>. The default output is XML, and formats are generally &quot;condensed&quot;. Use <b>--pretty</b> for more human-readable variations.</p>
<p>repo Manifest Format</p>
<p>A repo manifest describes the structure of a repo client; that is the directories that are visible and where they should be obtained from with git.</p>
<p>The basic structure of a manifest is a bare Git repository holding a single `default.xml` XML file in the top level directory.</p>
<p>Manifests are inherently version controlled, since they are kept within a Git repository. Updates to manifests are automatically obtained by clients during `repo sync`.</p>
<p>[TOC]</p>
<p>XML File Format</p>
<p>A manifest XML file (e.g. `default.xml`) roughly conforms to the following DTD:</p>
<p>```xml &lt;!DOCTYPE manifest [</p>
<dl> 
<dt>&lt;!ELEMENT manifest (notice?,</dt> 
<dd>remote*, default?, manifest-server?, submanifest*?, remove-project*, project*, extend-project*, repo-hooks?, superproject?, contactinfo?, include*)&gt;</dd>
<dd>&lt;!ELEMENT notice (#PCDATA)&gt;</dd> 
 
<dd>&lt;!ELEMENT remote (annotation*)&gt; &lt;!ATTLIST remote name ID #REQUIRED&gt; &lt;!ATTLIST remote alias CDATA #IMPLIED&gt; &lt;!ATTLIST remote fetch CDATA #REQUIRED&gt; &lt;!ATTLIST remote pushurl CDATA #IMPLIED&gt; &lt;!ATTLIST remote review CDATA #IMPLIED&gt; &lt;!ATTLIST remote revision CDATA #IMPLIED&gt;</dd> 
 
<dd>&lt;!ELEMENT default EMPTY&gt; &lt;!ATTLIST default remote IDREF #IMPLIED&gt; &lt;!ATTLIST default revision CDATA #IMPLIED&gt; &lt;!ATTLIST default dest-branch CDATA #IMPLIED&gt; &lt;!ATTLIST default upstream CDATA #IMPLIED&gt; &lt;!ATTLIST default sync-j CDATA #IMPLIED&gt; &lt;!ATTLIST default sync-c CDATA #IMPLIED&gt; &lt;!ATTLIST default sync-s CDATA #IMPLIED&gt; &lt;!ATTLIST default sync-tags CDATA #IMPLIED&gt;</dd> 
 
<dd>&lt;!ELEMENT manifest-server EMPTY&gt; &lt;!ATTLIST manifest-server url CDATA #REQUIRED&gt;</dd> 
 
<dd>&lt;!ELEMENT submanifest EMPTY&gt; &lt;!ATTLIST submanifest name ID #REQUIRED&gt; &lt;!ATTLIST submanifest remote IDREF #IMPLIED&gt; &lt;!ATTLIST submanifest project CDATA #IMPLIED&gt; &lt;!ATTLIST submanifest manifest-name CDATA #IMPLIED&gt; &lt;!ATTLIST submanifest revision CDATA #IMPLIED&gt; &lt;!ATTLIST submanifest path CDATA #IMPLIED&gt; &lt;!ATTLIST submanifest groups CDATA #IMPLIED&gt; &lt;!ATTLIST submanifest default-groups CDATA #IMPLIED&gt;</dd></dl>
<dl> 
<dt>&lt;!ELEMENT project (annotation*,</dt> 
<dd>project*, copyfile*, linkfile*)&gt;</dd> 
<dt>&lt;!ATTLIST project name</dt> 
<dd>CDATA #REQUIRED&gt;</dd> 
<dt>&lt;!ATTLIST project path</dt> 
<dd>CDATA #IMPLIED&gt;</dd> 
<dt>&lt;!ATTLIST project remote</dt> 
<dd>IDREF #IMPLIED&gt;</dd> 
<dt>&lt;!ATTLIST project revision</dt> 
<dd>CDATA #IMPLIED&gt;</dd>
<dd>&lt;!ATTLIST project dest-branch CDATA #IMPLIED&gt; &lt;!ATTLIST project groups CDATA #IMPLIED&gt; &lt;!ATTLIST project sync-c CDATA #IMPLIED&gt; &lt;!ATTLIST project sync-s CDATA #IMPLIED&gt; &lt;!ATTLIST project sync-tags CDATA #IMPLIED&gt; &lt;!ATTLIST project upstream CDATA #IMPLIED&gt; &lt;!ATTLIST project clone-depth CDATA #IMPLIED&gt; &lt;!ATTLIST project force-path CDATA #IMPLIED&gt;</dd> 
 
<dd>&lt;!ELEMENT annotation EMPTY&gt; &lt;!ATTLIST annotation name CDATA #REQUIRED&gt; &lt;!ATTLIST annotation value CDATA #REQUIRED&gt; &lt;!ATTLIST annotation keep CDATA &quot;true&quot;&gt;</dd> 
 
<dd>&lt;!ELEMENT copyfile EMPTY&gt; &lt;!ATTLIST copyfile src CDATA #REQUIRED&gt; &lt;!ATTLIST copyfile dest CDATA #REQUIRED&gt;</dd> 
 
<dd>&lt;!ELEMENT linkfile EMPTY&gt; &lt;!ATTLIST linkfile src CDATA #REQUIRED&gt; &lt;!ATTLIST linkfile dest CDATA #REQUIRED&gt;</dd> 
 
<dd>&lt;!ELEMENT extend-project EMPTY&gt; &lt;!ATTLIST extend-project name CDATA #REQUIRED&gt; &lt;!ATTLIST extend-project path CDATA #IMPLIED&gt; &lt;!ATTLIST extend-project dest-path CDATA #IMPLIED&gt; &lt;!ATTLIST extend-project groups CDATA #IMPLIED&gt; &lt;!ATTLIST extend-project revision CDATA #IMPLIED&gt; &lt;!ATTLIST extend-project remote CDATA #IMPLIED&gt; &lt;!ATTLIST extend-project dest-branch CDATA #IMPLIED&gt; &lt;!ATTLIST extend-project upstream CDATA #IMPLIED&gt; &lt;!ATTLIST extend-project base-rev CDATA #IMPLIED&gt;</dd> 
 
<dd>&lt;!ELEMENT remove-project EMPTY&gt; &lt;!ATTLIST remove-project name CDATA #IMPLIED&gt; &lt;!ATTLIST remove-project path CDATA #IMPLIED&gt; &lt;!ATTLIST remove-project optional CDATA #IMPLIED&gt; &lt;!ATTLIST remove-project base-rev CDATA #IMPLIED&gt;</dd> 
 
<dd>&lt;!ELEMENT repo-hooks EMPTY&gt; &lt;!ATTLIST repo-hooks in-project CDATA #REQUIRED&gt; &lt;!ATTLIST repo-hooks enabled-list CDATA #REQUIRED&gt;</dd> 
 
<dd>&lt;!ELEMENT superproject EMPTY&gt; &lt;!ATTLIST superproject name CDATA #REQUIRED&gt; &lt;!ATTLIST superproject remote IDREF #IMPLIED&gt; &lt;!ATTLIST superproject revision CDATA #IMPLIED&gt;</dd> 
 
<dd>&lt;!ELEMENT contactinfo EMPTY&gt; &lt;!ATTLIST contactinfo bugurl CDATA #REQUIRED&gt;</dd> 
 
<dd>&lt;!ELEMENT include EMPTY&gt; &lt;!ATTLIST include name CDATA #REQUIRED&gt; &lt;!ATTLIST include groups CDATA #IMPLIED&gt; &lt;!ATTLIST include revision CDATA #IMPLIED&gt;</dd></dl>
<p>]&gt; ```</p>
<p>For compatibility purposes across repo releases, all unknown elements are silently ignored. However, repo reserves all possible names for itself for future use. If you want to use custom elements, the `x-*` namespace is reserved for that purpose, and repo guarantees to never allocate any corresponding names.</p>
<p>A description of the elements and their attributes follows.</p>
<p>Element manifest</p>
<p>The root element of the file.</p>
<p>Element notice</p>
<p>Arbitrary text that is displayed to users whenever `repo sync` finishes. The content is simply passed through as it exists in the manifest.</p>
<p>Element remote</p>
<p>One or more remote elements may be specified. Each remote element specifies a Git URL shared by one or more projects and (optionally) the Gerrit review server those projects upload changes through.</p>
<p>Attribute `name`: A short name unique to this manifest file. The name specified here is used as the remote name in each project's .git/config, and is therefore automatically available to commands like `git fetch`, `git remote`, `git pull` and `git push`.</p>
<p>Attribute `alias`: The alias, if specified, is used to override `name` to be set as the remote name in each project's .git/config. Its value can be duplicated while attribute `name` has to be unique in the manifest file. This helps each project to be able to have same remote name which actually points to different remote url.</p>
<p>Attribute `fetch`: The Git URL prefix for all projects which use this remote. Each project's name is appended to this prefix to form the actual URL used to clone the project.</p>
<p>Attribute `pushurl`: The Git &quot;push&quot; URL prefix for all projects which use this remote. Each project's name is appended to this prefix to form the actual URL used to &quot;git push&quot; the project. This attribute is optional; if not specified then &quot;git push&quot; will use the same URL as the `fetch` attribute.</p>
<p>Attribute `review`: Hostname of the Gerrit server where reviews are uploaded to by `repo upload`. This attribute is optional; if not specified then `repo upload` will not function.</p>
<p>Attribute `revision`: Name of a Git branch (e.g. `main` or `refs/heads/main`). Remotes with their own revision will override the default revision.</p>
<p>Element default</p>
<p>At most one default element may be specified. Its remote and revision attributes are used when a project element does not specify its own remote or revision attribute.</p>
<p>Attribute `remote`: Name of a previously defined remote element. Project elements lacking a remote attribute of their own will use this remote.</p>
<p>Attribute `revision`: Name of a Git branch (e.g. `main` or `refs/heads/main`). Project elements lacking their own revision attribute will use this revision.</p>
<p>Attribute `dest-branch`: Name of a Git branch (e.g. `main`). Project elements not setting their own `dest-branch` will inherit this value. If this value is not set, projects will use `revision` by default instead.</p>
<p>Attribute `upstream`: Name of the Git ref in which a sha1 can be found. Used when syncing a revision locked manifest in <b>-c</b> mode to avoid having to sync the entire ref space. Project elements not setting their own `upstream` will inherit this value.</p>
<p>Attribute `sync-j`: Number of parallel jobs to use when synching.</p>
<p>Attribute `sync-c`: Set to true to only sync the given Git branch (specified in the `revision` attribute) rather than the whole ref space. Project elements lacking a sync-c element of their own will use this value.</p>
<p>Attribute `sync-s`: Set to true to also sync sub-projects.</p>
<p>Attribute `sync-tags`: Set to false to only sync the given Git branch (specified in the `revision` attribute) rather than the other ref tags.</p>
<p>Element manifest-server</p>
<p>At most one manifest-server may be specified. The url attribute is used to specify the URL of a manifest server, which is an XML RPC service.</p>
<p>See the [smart sync documentation](./smart-sync.md) for more details.</p>
<p>Element submanifest</p>
<p>One or more submanifest elements may be specified. Each element describes a single manifest to be checked out as a child.</p>
<p>Attribute `name`: A unique name (within the current (sub)manifest) for this submanifest. It acts as a default for `revision` below. The same name can be used for submanifests with different parent (sub)manifests.</p>
<p>Attribute `remote`: Name of a previously defined remote element. If not supplied the remote given by the default element is used.</p>
<p>Attribute `project`: The manifest project name. The project's name is appended onto its remote's fetch URL to generate the actual URL to configure the Git remote with. The URL gets formed as:</p>
<dl> 
 
<dd>${remote_fetch}/${project_name}.git</dd>
</dl>
<p>where ${remote_fetch} is the remote's fetch attribute and ${project_name} is the project's name attribute. The suffix &quot;.git&quot; is always appended as repo assumes the upstream is a forest of bare Git repositories. If the project has a parent element, its name will be prefixed by the parent's.</p>
<p>The project name must match the name Gerrit knows, if Gerrit is being used for code reviews.</p>
<p>`project` must not be empty, and may not be an absolute path or use &quot;.&quot; or &quot;..&quot; path components. It is always interpreted relative to the remote's fetch settings, so if a different base path is needed, declare a different remote with the new settings needed.</p>
<p>If not supplied the remote and project for this manifest will be used: `remote` cannot be supplied.</p>
<p>Projects from a submanifest and its submanifests are added to the submanifest::path:&lt;path_prefix&gt; group.</p>
<p>Attribute `manifest-name`: The manifest filename in the manifest project. If not supplied, `default.xml` is used.</p>
<p>Attribute `revision`: Name of a Git branch (e.g. &quot;main&quot; or &quot;refs/heads/main&quot;), tag (e.g. &quot;refs/tags/stable&quot;), or a commit hash. If not supplied, `name` is used.</p>
<p>Attribute `path`: An optional path relative to the top directory of the repo client where the submanifest repo client top directory should be placed. If not supplied, `revision` is used.</p>
<p>`path` may not be an absolute path or use &quot;.&quot; or &quot;..&quot; path components.</p>
<p>Attribute `groups`: List of additional groups to which all projects in the included submanifest belong. This appends and recurses, meaning all projects in submanifests carry all parent submanifest groups. Same syntax as the corresponding element of `project`.</p>
<p>Attribute `default-groups`: The list of manifest groups to sync if no `--groups=` parameter was specified at init. When that list is empty, use this list instead of &quot;default&quot; as the list of groups to sync.</p>
<p>Element project</p>
<p>One or more project elements may be specified. Each element describes a single Git repository to be cloned into the repo client workspace. You may specify Git-submodules by creating a nested project. Git-submodules will be automatically recognized and inherit their parent's attributes, but those may be overridden by an explicitly specified project element.</p>
<p>Attribute `name`: A unique name for this project. The project's name is appended onto its remote's fetch URL to generate the actual URL to configure the Git remote with. The URL gets formed as:</p>
<dl> 
 
<dd>${remote_fetch}/${project_name}.git</dd>
</dl>
<p>where ${remote_fetch} is the remote's fetch attribute and ${project_name} is the project's name attribute. The suffix &quot;.git&quot; is always appended as repo assumes the upstream is a forest of bare Git repositories. If the project has a parent element, its name will be prefixed by the parent's.</p>
<p>The project name must match the name Gerrit knows, if Gerrit is being used for code reviews.</p>
<p>&quot;name&quot; must not be empty, and may not be an absolute path or use &quot;.&quot; or &quot;..&quot; path components. It is always interpreted relative to the remote's fetch settings, so if a different base path is needed, declare a different remote with the new settings needed. These restrictions are not enforced for [Local Manifests].</p>
<p>Attribute `path`: An optional path relative to the top directory of the repo client where the Git working directory for this project should be placed. If not supplied the project &quot;name&quot; is used. If the project has a parent element, its path will be prefixed by the parent's.</p>
<p>&quot;path&quot; may not be an absolute path or use &quot;.&quot; or &quot;..&quot; path components. These restrictions are not enforced for [Local Manifests].</p>
<p>If you want to place files into the root of the checkout (e.g. a README or Makefile or another build script), use the [copyfile] or [linkfile] elements instead.</p>
<p>Attribute `remote`: Name of a previously defined remote element. If not supplied the remote given by the default element is used.</p>
<p>Attribute `revision`: Name of the Git branch the manifest wants to track for this project. Names can be relative to refs/heads (e.g. just &quot;main&quot;) or absolute (e.g. &quot;refs/heads/main&quot;). Tags and/or explicit SHA-1s should work in theory, but have not been extensively tested. If not supplied the revision given by the remote element is used if applicable, else the default element is used.</p>
<p>Attribute `dest-branch`: Name of a Git branch (e.g. `main`). When using `repo upload`, changes will be submitted for code review on this branch. If unspecified both here and in the default element, `revision` is used instead.</p>
<p>Attribute `groups`: List of groups to which this project belongs, whitespace or comma separated. All projects belong to the group &quot;all&quot;, and each project automatically belongs to a group of its name:`name` and path:`path`. E.g. for `&lt;project name=&quot;monkeys&quot; path=&quot;barrel-of&quot;/&gt;`, that project definition is implicitly in the following manifest groups: default, name:monkeys, and path:barrel-of. If you place a project in the group &quot;notdefault&quot;, it will not be automatically downloaded by repo. If the project has a parent element, the `name` and `path` here are the prefixed ones.</p>
<p>Attribute `sync-c`: Set to true to only sync the given Git branch (specified in the `revision` attribute) rather than the whole ref space.</p>
<p>Attribute `sync-s`: Set to true to also sync sub-projects.</p>
<p>Attribute `upstream`: Name of the Git ref in which a sha1 can be found. Used when syncing a revision locked manifest in <b>-c</b> mode to avoid having to sync the entire ref space.</p>
<p>Attribute `clone-depth`: Set the depth to use when fetching this project. If specified, this value will override any value given to repo init with the <b>--depth</b> option on the command line.</p>
<p>Attribute `force-path`: Set to true to force this project to create the local mirror repository according to its `path` attribute (if supplied) rather than the `name` attribute. This attribute only applies to the local mirrors syncing, it will be ignored when syncing the projects in a client working directory.</p>
<p>Element extend-project</p>
<p>Modify the attributes of the named project.</p>
<p>This element is mostly useful in a local manifest file, to modify the attributes of an existing project without completely replacing the existing project definition. This makes the local manifest more robust against changes to the original manifest.</p>
<p>Attribute `path`: If specified, limit the change to projects checked out at the specified path, rather than all projects with the given name.</p>
<p>Attribute `dest-path`: If specified, a path relative to the top directory of the repo client where the Git working directory for this project should be placed. This is used to move a project in the checkout by overriding the existing `path` setting.</p>
<p>Attribute `groups`: List of additional groups to which this project belongs. Same syntax as the corresponding element of `project`.</p>
<p>Attribute `revision`: If specified, overrides the revision of the original project. Same syntax as the corresponding element of `project`.</p>
<p>Attribute `remote`: If specified, overrides the remote of the original project. Same syntax as the corresponding element of `project`.</p>
<p>Attribute `dest-branch`: If specified, overrides the dest-branch of the original project. Same syntax as the corresponding element of `project`.</p>
<p>Attribute `upstream`: If specified, overrides the upstream of the original project. Same syntax as the corresponding element of `project`.</p>
<p>Attribute `base-rev`: If specified, adds a check against the revision to be extended. Manifest parse will fail and give a list of mismatch extends if the revisions being extended have changed since base-rev was set. Intended for use with layered manifests using hash revisions to prevent patch branches hiding newer upstream revisions. Also compares named refs like branches or tags but is misleading if branches are used as base-rev. Same syntax as the corresponding element of `project`.</p>
<p>Element annotation</p>
<p>Zero or more annotation elements may be specified as children of a project or remote element. Each element describes a name-value pair. For projects, this name-value pair will be exported into each project's environment during a 'forall' command, prefixed with `REPO__`. In addition, there is an optional attribute &quot;keep&quot; which accepts the case insensitive values &quot;true&quot; (default) or &quot;false&quot;. This attribute determines whether or not the annotation will be kept when exported with the manifest subcommand.</p>
<p>Element copyfile</p>
<p>Zero or more copyfile elements may be specified as children of a project element. Each element describes a src-dest pair of files; the &quot;src&quot; file will be copied to the &quot;dest&quot; place during `repo sync` command.</p>
<p>&quot;src&quot; is project relative, &quot;dest&quot; is relative to the top of the tree. Copying from paths outside of the project or to paths outside of the repo client is not allowed.</p>
<p>&quot;src&quot; and &quot;dest&quot; must be files. Directories or symlinks are not allowed. Intermediate paths must not be symlinks either.</p>
<p>Parent directories of &quot;dest&quot; will be automatically created if missing.</p>
<p>Element linkfile</p>
<p>It's just like copyfile and runs at the same time as copyfile but instead of copying it creates a symlink.</p>
<p>The symlink is created at &quot;dest&quot; (relative to the top of the tree) and points to the path specified by &quot;src&quot; which is a path in the project.</p>
<p>Parent directories of &quot;dest&quot; will be automatically created if missing.</p>
<p>The symlink target may be a file or directory, but it may not point outside of the repo client.</p>
<p>Element remove-project</p>
<p>Deletes a project from the internal manifest table, possibly allowing a subsequent project element in the same manifest file to replace the project with a different source.</p>
<p>This element is mostly useful in a local manifest file, where the user can remove a project, and possibly replace it with their own definition.</p>
<p>The project `name` or project `path` can be used to specify the remove target meaning one of them is required. If only name is specified, all projects with that name are removed.</p>
<p>If both name and path are specified, only projects with the same name and path are removed, meaning projects with the same name but in other locations are kept.</p>
<p>If only path is specified, a matching project is removed regardless of its name. Logic otherwise behaves like both are specified.</p>
<p>Attribute `optional`: Set to true to ignore remove-project elements with no matching `project` element.</p>
<p>Attribute `base-rev`: If specified, adds a check against the revision to be removed. Manifest parse will fail and give a list of mismatch removes if the revisions being removed have changed since base-rev was set. Intended for use with layered manifests using hash revisions to prevent patch branches hiding newer upstream revisions. Also compares named refs like branches or tags but is misleading if branches are used as base-rev. Same syntax as the corresponding element of `project`.</p>
<p>Element repo-hooks</p>
<p>NB: See the [practical documentation](./repo-hooks.md) for using repo hooks.</p>
<p>Only one repo-hooks element may be specified at a time. Attempting to redefine it will fail to parse.</p>
<p>Attribute `in-project`: The project where the hooks are defined. The value must match the `name` attribute (**not** the `path` attribute) of a previously defined `project` element.</p>
<p>Attribute `enabled-list`: List of hooks to use, whitespace or comma separated.</p>
<p>Element superproject</p>
<p>*** *Note*: This is currently a WIP. ***</p>
<p>NB: See the [git superprojects documentation]( https://en.wikibooks.org/wiki/Git/Submodules_and_Superprojects) for background information.</p>
<p>This element is used to specify the URL of the superproject. It has &quot;name&quot; and &quot;remote&quot; as atrributes. Only &quot;name&quot; is required while the others have reasonable defaults. At most one superproject may be specified. Attempting to redefine it will fail to parse.</p>
<p>Attribute `name`: A unique name for the superproject. This attribute has the same meaning as project's name attribute. See the [element project](#element-project) for more information.</p>
<p>Attribute `remote`: Name of a previously defined remote element. If not supplied the remote given by the default element is used.</p>
<p>Attribute `revision`: Name of the Git branch the manifest wants to track for this superproject. If not supplied the revision given by the remote element is used if applicable, else the default element is used.</p>
<p>Element contactinfo</p>
<p>*** *Note*: This is currently a WIP. ***</p>
<p>This element is used to let manifest authors self-register contact info. It has &quot;bugurl&quot; as a required atrribute. This element can be repeated, and any later entries will clobber earlier ones. This would allow manifest authors who extend manifests to specify their own contact info.</p>
<p>Attribute `bugurl`: The URL to file a bug against the manifest owner.</p>
<p>Element include</p>
<p>This element provides the capability of including another manifest file into the originating manifest. Normal rules apply for the target manifest to include - it must be a usable manifest on its own.</p>
<p>Attribute `name`: the manifest to include, specified relative to the manifest repository's root.</p>
<p>&quot;name&quot; may not be an absolute path or use &quot;.&quot; or &quot;..&quot; path components. These restrictions are not enforced for [Local Manifests].</p>
<p>Attribute `groups`: List of additional groups to which all projects in the included manifest belong. This appends and recurses, meaning all projects in included manifests carry all parent include groups. Same syntax as the corresponding element of `project`.</p>
<p>Attribute `revision`: Name of a Git branch (e.g. `main` or `refs/heads/main`) default to which all projects in the included manifest belong.</p>
<p>Local Manifests</p>
<p>Additional remotes and projects may be added through local manifest files stored in `$TOP_DIR/.repo/local_manifests/*.xml`.</p>
<p>For example:</p>
<dl> 
 
<dd>$ ls .repo/local_manifests</dd> 
 
<dd>local_manifest.xml another_local_manifest.xml</dd> 
 
<dd>$ cat .repo/local_manifests/local_manifest.xml</dd> 
 
<dd>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt; &lt;manifest&gt;</dd> 
 
<dd>&lt;project path=&quot;manifest&quot;</dd> 
 
<dd>name=&quot;tools/manifest&quot; /&gt;</dd> 
 
<dd>&lt;project path=&quot;platform-manifest&quot;</dd> 
 
<dd>name=&quot;platform/manifest&quot; /&gt;</dd> 
 
<dd>&lt;/manifest&gt;</dd>
</dl>
<p>Users may add projects to the local manifest(s) prior to a `repo sync` invocation, instructing repo to automatically download and manage these extra projects.</p>
<p>Manifest files stored in `$TOP_DIR/.repo/local_manifests/*.xml` will be loaded in alphabetical order.</p>
<p>Projects from local manifest files are added into local::&lt;local manifest filename&gt; group.</p>
<p>The legacy `$TOP_DIR/.repo/local_manifest.xml` path is no longer supported.</p> <h3>[copyfile]: #Element-copyfile [linkfile]: #Element-linkfile [Local Manifests]:</h3>
<p>#local-manifests</p>
