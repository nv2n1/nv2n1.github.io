---

title: "hawkey(3)"
name: "hawkey"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hawkey/"
description: "hawkey – Hawkey Documentation"
---

<p>hawkey – Hawkey Documentation</p>
<p>Contents:</p> <h2>API CHANGES</h2> <h3>Contents</h3> <dl> 
<dt>•</dt> 
<dd>API Changes</dd>
</dl> <ul> <li>Introduction</li> <li>Changes in 0.2.10</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.2.11</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.0</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <ul> <li>Query: key for reponame filtering</li> <li>Repo initialization</li> <li>Query installs obsoleted</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <ul> <li>Query: filtering by repository with the reponame key</li> <li>Package: removed methods for direct EVR comparison</li> <li>Repo initialization</li> <li>Query installs obsoleted</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.1</dd>
</dl> <ul> <li>Query: <b>hy_query_filter_package_in()</b> takes a new parameter</li> <li>Removed <b>hy_query_filter_obsoleting()</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.2</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Removed <b>hy_packagelist_of_obsoletes</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.3</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Renamed <b>hy_package_get_nvra</b> to <b>hy_package_get_nevra</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.4</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>pkg.__repr__()</b> is more verbose now</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.8</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>New parameter <b>rootdir</b> to <b>hy_sack_create()</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Forms recognized by <b>Subject</b> are no longer an instance-scope setting</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.9</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <ul> <li>Flags for <b>hy_sack_create</b></li> <li><b>hy_sack_get_cache_path</b> is renamed to <b>hy_sack_get_cache_dir</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <ul> <li><b>make_cache_dir</b> for Sack's constructor</li> <li><b>cache_path</b> property of <b>Sack</b> renamed to <b>cache_dir</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.3.11</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <ul> <li><b>hy_goal_package_obsoletes()</b> removed, <b>hy_goal_list_obsoleted_by_package()</b> provided instead</li> <li><b>hy_goal_list_erasures()</b> does not report obsoletes</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.4.5</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Query: <b>hy_query_filter_latest()</b> now filter latest packages ignoring architecture</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.4.13</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Deprecated <b>hy_package_get_update_*</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.4.15</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>hy_goal_write_debugdata()</b> takes a directory parameter</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <ul> <li><b>Goal.write_debugdata()</b> takes a directory parameter</li> <li>Package: string attributes are represented by Unicode object</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.4.18</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Deprecated <b>hy_advisory_get_filenames</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <ul> <li><b>Repo()</b> does not accept <b>cost</b> keyword argument</li> <li>Deprecated <b>_hawkey.Advisory.filenames</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.4.19</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Advisory attributes in Unicode</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.5.2</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>hy_chksum_str</b> returns NULL</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.5.3</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <ul> <li>New parameter <b>logfile</b> to <b>hy_sack_create()</b></li> <li>Deprecated <b>hy_create_cmdline_repo()</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <ul> <li>New optional parameter <b>logfile</b> to <b>Sack</b> constructor</li> <li><b>cache_path</b> property of <b>Sack</b> renamed to <b>cache_dir</b></li> <li>Deprecated <b>Sack</b> method <b>create_cmdline_repo()</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.5.4</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Goal: <b>install()</b> takes a new optional parameter</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.5.5</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Renamed <b>hy_sack_load_yum_repo</b> to <b>hy_sack_load_repo</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Sack method <i>load_yum_repo</i> has been renamed to <b>Sack.load_repo()</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.5.7</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <ul> <li>Package: file attribute is represented by list of Unicode objects</li> <li>Sack: <i>list_arches</i> method returns list of Unicode objects</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.5.9</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Core</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Deprecated <b>hy_goal_req_has_distupgrade()</b>, <b>hy_goal_req_has_erase()</b> and <b>hy_goal_req_has_upgrade()</b> functions</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Python bindings</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Deprecated Goal methods <b>Goal.req_has_distupgrade_all()</b>, <b>Goal.req_has_erase()</b> and <b>Goal.req_has_upgrade_all()</b></dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Changes in 0.6.2</dd>
</dl> <ul> <li>Core</li> <li>Python bindings</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Advisory: The <b>filename</b> property is removed along with the C API</dd>
</dl>
<h3>Introduction</h3>
<p>This document describes the API changes the library users should be aware of before upgrading to each respective version. It is our plan to have the amount of changes requiring changing the client code go to a minimum after the library hits the 1.0.0 version.</p>
<p>Depracated API items (classes, methods, etc.) are designated as such in this document. The first release where support for such items can be dropped entirely must be issued at <i>least five months</i> after the issue of the release that announced the deprecation and at the same time have, relatively to the deprecating release, either:</p> <ul> <li>a higher major version number, or</li> <li>a higher minor version number, or</li> <li>a patchlevel number that is <i>by at least five</i> greater.</li>
</ul><p>These criteria are likely to tighten in the future as hawkey matures.</p>
<p>Actual changes in the API are then announced in this document as well. ABI changes including changes in functions' parameter counts or types or removal of public symbols from <b>libhawkey</b> imply an increase in the library's SONAME version.</p> <h3>Changes in 0.2.10</h3> <h3>Python bindings</h3>
<p><b>Query.filter()</b> now returns a new instance of <b>Query</b>, the same as the original with the new filtering applied. This allows for greater flexibility handling the <b>Query</b> objects and resembles the way <b>QuerySets</b> behave in Django.</p>
<p>In practice the following code will stop working as expected:</p> 
<pre>q = hawkey.Query(self.sack)
q.filter(name__eq=&quot;flying&quot;)
# processing the query ...
</pre>
<p>It needs to be changed to:</p> 
<pre>q = hawkey.Query(self.sack)
q = q.filter(name__eq=&quot;flying&quot;)
# processing the query ...
</pre>
<p>The original semantics is now available via the <b>Query.filterm()</b> method, so the following will also work:</p> 
<pre>q = hawkey.Query(self.sack)
q.filterm(name__eq=&quot;flying&quot;)
# processing the query ...
</pre>
<h3>Changes in 0.2.11</h3> <h3>Python bindings</h3>
<p>In Python's <b>Package</b> instances accessors for string attributes now return None instead of the empty string if the attribute is missing (for instance a <b>pkg.sourcerpm</b> now returns None if <b>pkg</b> is a source rpm package already).</p>
<p>This change is towards a more conventional Python practice. Also, this leaves the empty string return value free to be used when it is actually the case.</p> <h3>Changes in 0.3.0</h3> <h3>Core</h3> <h3>Query: key for reponame filtering</h3>
<p>The Query key value used for filtering by the repo name is <b>HY_PKG_REPONAME</b> now (was <b>HY_PKG_REPO</b>). The old value was misleading.</p> <h3>Repo initialization</h3>
<p><b>hy_repo_create()</b> for Repo object initialization now needs to be passed a name of the repository.</p> <h3>Query installs obsoleted</h3>
<p>All Goal methods accepting Query as the means of selecting packages, such as <b>hy_goal_install_query()</b> have been replaced with their Selector counterparts. Selector structures have been introduced for the particular purpose of specifying a package that best matches the given criteria and at the same time is suitable for installation. For a discussion of this decision see Selectors are not Queries.</p> <h3>Python bindings</h3> <h3>Query: filtering by repository with the reponame key</h3>
<p>Similar change happened in Python, the following constructs:</p> 
<pre>q = q.filter(repo=&quot;updates&quot;)
</pre>
<p>need to be changed to:</p> 
<pre>q = q.filter(reponame=&quot;updates&quot;)
</pre>
<p>The old version of this didn't allow using the same string to both construct the query and dynamically get the reponame attribute from the returned packages (used e.g. in DNF to search by user-specified criteria).</p> <h3>Package: removed methods for direct EVR comparison</h3>
<p>The following will no longer work:</p> 
<pre>if pkg.evr_eq(some_other_pkg):
    ...
</pre>
<p>Instead use the result of <b>pkg.evr_cmp</b>, for instance:</p> 
<pre>if pkg.evr_cmp(some_other_pkg) == 0:
    ...
</pre>
<p>This function compares only the EVR part of a package, not the name. Since it rarely make sense to compare versions of packages of different names, the following is suggested:</p> 
<pre>if pkg == some_other_pkg:
    ...
</pre>
<h3>Repo initialization</h3>
<p>All instantiations of <b>hawkey.Repo</b> now must be given the name of the Repo. The following will now fail:</p> 
<pre>r = hawkey.Repo()
r.name = &quot;fedora&quot;
</pre>
<p>Use this instead:</p> 
<pre>r = hawkey.Repo(&quot;fedora&quot;)
</pre>
<h3>Query installs obsoleted</h3>
<p>See Query installs obsoleted in the C section. In Python Queries will no longer work as goal target specifiers, the following will fail:</p> 
<pre>q = hawkey.Query(sack)
q.filter(name=&quot;gimp&quot;)
goal.install(query=q)
</pre>
<p>Instead use:</p> 
<pre>sltr = hawkey.Selector(sack)
sltr.set(name=&quot;gimp&quot;)
goal.install(select=sltr)
</pre>
<p>Or a convenience notation:</p> 
<pre>goal.install(name=&quot;gimp&quot;)
</pre>
<h3>Changes in 0.3.1</h3> <h3>Query: <b>hy_query_filter_package_in()</b> takes a new parameter</h3>
<p><b>keyname</b> parameter was added to the function signature. The new parameter allows filtering by a specific relation to the resulting packages, for instance:</p> 
<pre>hy_query_filter_package_in(q, HY_PKG_OBSOLETES, HY_EQ, pset)
</pre>
<p>only leaves the packages obsoleting a package in <b>pset</b> a part of the result.</p> <h3>Removed <b>hy_query_filter_obsoleting()</b></h3>
<p>The new version of <b>hy_query_filter_package_in()</b> handles this now, see above.</p>
<p>In Python, the following is no longer supported:</p> 
<pre>q = query.filter(obsoleting=1)
</pre>
<p>The equivalent new syntax is:</p> 
<pre>installed = hawkey.Query(sack).filter(reponame=SYSTEM_REPO_NAME)
q = query.filter(obsoletes=installed)
</pre>
<h3>Changes in 0.3.2</h3> <h3>Removed <b>hy_packagelist_of_obsoletes</b>.</h3>
<p>The function was not systematic. Same result is achieved by obtaining obsoleting reldeps from a package and then trying to find the installed packages that provide it. In Python:</p> 
<pre>q = hawkey.Query(sack).filter(reponame=SYSTEM_REPO_NAME, provides=pkg.obsoletes)
</pre>
<h3>Changes in 0.3.3</h3> <h3>Renamed <b>hy_package_get_nvra</b> to <b>hy_package_get_nevra</b></h3>
<p>The old name was by error, the functionality has not changed: this function has always returned the full NEVRA, skipping the epoch part when it's 0.</p> <h3>Changes in 0.3.4</h3> <h3>Python bindings</h3> <h3><b>pkg.__repr__()</b> is more verbose now</h3>
<p>Previously, <b>repr(pkg)</b> would yield for instance <b>&lt;_hawkey.Package object,</b> <b>id: 5&gt;</b>. Now more complete information is present, including the package's NEVRA and repository: <b>&lt;hawkey.Package object id 5, foo-2-9\.noarch,</b> <b>@System&gt;</b>.</p>
<p>Also notice that the representation now mentions the final <b>hawkey.Package</b> type, not <b>_hawkey.Package</b>. Note that these are currently the same.</p> <h3>Changes in 0.3.8</h3> <h3>Core</h3> <h3>New parameter <b>rootdir</b> to <b>hy_sack_create()</b></h3>
<p><b>hy_sack_create()</b> now accepts third argument, <b>rootdir</b>. This can be used to tell Hawkey that we are intending to do transactions in a changeroot, not in the current root. It effectively makes use of the RPM database found under <b>rootdir</b>. To make your code compile in 0.3.8 without changing functionality, change:</p> 
<pre>HySack sack = hy_sack_create(cachedir, arch);
</pre>
<p>to:</p> 
<pre>HySack sack = hy_sack_create(cachedir, arch, NULL);
</pre>
<h3>Python bindings</h3> <h3>Forms recognized by <b>Subject</b> are no longer an instance-scope setting</h3>
<p>It became necessary to differentiate between the default forms used by <b>subject.nevra_possibilities()</b> and <b>subject.nevra_possibilities_real()</b>. Therefore there is little sense in setting the default form for an entire <b>Subject</b> instance. The following code:</p> 
<pre>subj = hawkey.Subject(&quot;input&quot;, form=hawkey.FORM_NEVRA)
result = list(subj.nevra_possibilities())
</pre>
<p>is thus replaced by:</p> 
<pre>subj = hawkey.Subject(&quot;input&quot;)
result = list(subj.nevra_possibilities(form=hawkey.FORM_NEVRA))
</pre>
<h3>Changes in 0.3.9</h3> <h3>Core</h3> <h3>Flags for <b>hy_sack_create</b></h3>
<p><b>hy_sack_create()</b> now accepts fourth argument, <b>flags</b>, introduced to modify the sack behavior with boolean flags. Currently only one flag is supported, <b>HY_MAKE_CACHE_DIR</b>, which causes the cache directory to be created if it doesn't exist yet. To preserve the previous behavior, change the following:</p> 
<pre>HySack sack = hy_sack_create(cachedir, arch, rootdir);
</pre>
<p>into:</p> 
<pre>HySack sack = hy_sack_create(cachedir, arch, rootdir, HY_MAKE_CACHE_DIR);
</pre>
<h3><b>hy_sack_get_cache_path</b> is renamed to <b>hy_sack_get_cache_dir</b></h3>
<p>Update your code by mechanically replacing the name.</p> <h3>Python bindings</h3> <h3><b>make_cache_dir</b> for Sack's constructor</h3>
<p>A new sack by default no longer automatically creates the cache directory. To get the old behavior, append <b>make_cache_dir=True</b> to the <b>Sack.__init__()</b> arguments, that is change the following:</p> 
<pre>sack = hawkey.Sack(...)
</pre>
<p>to:</p> 
<pre>sack = hawkey.Sack(..., make_cache_dir=True)
</pre>
<h3><b>cache_path</b> property of <b>Sack</b> renamed to <b>cache_dir</b></h3>
<p>Reflects the similar change in C API.</p> <h3>Changes in 0.3.11</h3> <h3>Core</h3> <h3><b>hy_goal_package_obsoletes()</b> removed, <b>hy_goal_list_obsoleted_by_package()</b> provided instead</h3>
<p><b>hy_goal_package_obsoletes()</b> was flawed in that it only returned a single obsoleted package (in general, package can obsolete arbitrary number of packages and upgrade a package of the same name which is also reported as an obsolete). Use <b>hy_goal_list_obsoleted_by_package()</b> instead, to see the complete set of packages that inclusion of the given package in an RPM transaction will cause to be removed.</p> <h3><b>hy_goal_list_erasures()</b> does not report obsoletes</h3>
<p>In other words, <b>hy_goal_list_erasures()</b> and <b>hy_goal_list_obsoleted()</b> return disjoint sets.</p> <h3>Python bindings</h3>
<p>Directly reflecting the core changes. In particular, instead of:</p> 
<pre>obsoleted_pkg = goal.package_obsoletes(pkg)
</pre>
<p>use:</p> 
<pre>obsoleted = goal.obsoleted_by_package(pkg) # list
obsoleted_pkg = obsoleted[0]
</pre>
<h3>Changes in 0.4.5</h3> <h3>Core</h3> <h3>Query: <b>hy_query_filter_latest()</b> now filter latest packages ignoring architecture</h3>
<p>For old function behavior use new function <b>hy_query_filter_latest_per_arch()</b></p> <h3>Python bindings</h3>
<p>In Python's <b>Query</b> option <b>latest</b> in <b>Query.filter()</b> now filter only the latest packages ignoring architecture. The original semantics for filtering latest packages for each arch is now available via <b>latest_per_arch</b> option.</p>
<p>For example there are these packages in sack:</p> 
<pre>glibc-2.17-4.fc19.x86_64
glibc-2.16-24.fc18.x86_64
glibc-2.16-24.fc18.i686
&gt;&gt;&gt; q = hawkey.Query(self.sack).filter(name=&quot;glibc&quot;)
&gt;&gt;&gt; map(str, q.filter(latest=True))
['glibc-2.17-4.fc19.x86_64']
&gt;&gt;&gt; map(str, q.filter(latest_per_arch=True))
['glibc-2.17-4.fc19.x86_64', 'glibc-2.16-24.fc18.i686']
</pre>
<h3>Changes in 0.4.13</h3> <h3>Core</h3> <h3>Deprecated <b>hy_package_get_update_*</b></h3>
<p>The functions were deprecated because there can be multiple advisories referring to a single package. Please use the new function <b>hy_package_get_advisories()</b> which returns all these advisories. New functions <b>hy_advisory_get_*</b> provide the data retrieved by the deprecated functions.</p>
<p>The only exception is the <b>hy_package_get_update_severity()</b> which will be dropped without any replacement. However advisory types and severity levels are distinguished from now and the type is accessible via <b>hy_advisory_get_type()</b>. Thus enum <b>HyUpdateSeverity</b> was also deprecated. A new <b>HyAdvisoryType</b> should be used instead.</p>
<p>The old functions will be dropped after 2014-07-07.</p> <h3>Changes in 0.4.15</h3> <h3>Core</h3> <h3><b>hy_goal_write_debugdata()</b> takes a directory parameter</h3>
<p><b>hy_goal_write_debugdata()</b> has a new <i>const char *dir</i> argument to communicate the target directory for the debugging data. The old call:</p> 
<pre>hy_goal_write_debugdata(goal);
</pre>
<p>should be changed to achieve the same behavior to:</p> 
<pre>hy_goal_write_debugdata(goal, &quot;./debugdata&quot;);
</pre>
<h3>Python bindings</h3> <h3><b>Goal.write_debugdata()</b> takes a directory parameter</h3>
<p>Analogous to core changes.</p> <h3>Package: string attributes are represented by Unicode object</h3>
<p>Attributes <b>baseurl</b>, <b>location</b>, <b>sourcerpm</b>, <b>version</b>, <b>release</b>, <b>name</b>, <b>arch</b>, <b>description</b>, <b>evr</b>, <b>license</b>, <b>packager</b>, <b>reponame</b>, <b>summary</b> and <b>url</b> of Package object return Unicode string.</p> <h3>Changes in 0.4.18</h3> <h3>Core</h3> <h3>Deprecated <b>hy_advisory_get_filenames</b></h3>
<p>The function was deprecated because we need more information about packages listed in an advisory than just file names. Please use the new function <b>hy_advisory_get_packages()</b> in combination with <b>hy_advisorypkg_get_string()</b> to obtain the data originally provided by the deprecated function.</p>
<p>The old function will be dropped after 2014-10-15 AND no sooner than in 0.4.21.</p> <h3>Python bindings</h3> <h3><b>Repo()</b> does not accept <b>cost</b> keyword argument</h3>
<p>Instead of:</p> 
<pre>r = hawkey.Repo('name', cost=30)
</pre>
<p>use:</p> 
<pre>r = hawkey.Repo('name')
r.cost = 30
</pre>
<p>Also previously when no <b>cost</b> was given it defaulted to 1000. Now the default is 0. Both these aspects were present by mistake and the new interface is consistent with the C library.</p> <h3>Deprecated <b>_hawkey.Advisory.filenames</b></h3>
<p>The attribute was deprecated because the underlying C function was also deprecated. Please use the new attribute <b>packages</b> and the attribute <b>filename</b> of the returned objects to obtain the data originally provided by the deprecated attribute.</p>
<p>The old attribute will be dropped after 2014-10-15 AND no sooner than in 0.4.21.</p> <h3>Changes in 0.4.19</h3> <h3>Python bindings</h3> <h3>Advisory attributes in Unicode</h3>
<p>All string attributes of <b>Advisory</b> and <b>AdvisoryRef</b> objects (except the deprecated <b>filenames</b> attribute) are Unicode objects now.</p> <h3>Changes in 0.5.2</h3> <h3>Core</h3> <h3><b>hy_chksum_str</b> returns NULL</h3>
<p>Previously, the function <b>hy_chksum_str</b> would cause a segmentation fault when it was used with incorrect type value. Now it correctly returns NULL if type parameter does not correspond to any of expected values.</p> <h3>Changes in 0.5.3</h3> <h3>Core</h3> <h3>New parameter <b>logfile</b> to <b>hy_sack_create()</b></h3>
<p><b>hy_sack_create()</b> now accepts fifth argument, <b>logfile</b> to customize log file path. If NULL parameter as <b>logfile</b> is given, then all debug records are written to <b>hawkey.log</b> in <b>cachedir</b>. To make your code compile in 0.5.3 without changing functionality, change:</p> 
<pre>HySack sack = hy_sack_create(cachedir, arch, rootdir, 0);
</pre>
<p>to:</p> 
<pre>HySack sack = hy_sack_create(cachedir, arch, rootdir, NULL, 0);
</pre>
<h3>Deprecated <b>hy_create_cmdline_repo()</b></h3>
<p>The function will be removed since <i>hy_add_cmdline_package</i> creates cmdline repository automatically.</p>
<p>The function will be dropped after 2015-06-23 AND no sooner than in 0.5.8.</p> <h3>Python bindings</h3> <h3>New optional parameter <b>logfile</b> to <b>Sack</b> constructor</h3>
<p>This addition lets user specify log file path from <b>Sack.__init__()</b></p> <h3><b>cache_path</b> property of <b>Sack</b> renamed to <b>cache_dir</b></h3>
<p>This change was already announced but it actually never happened.</p> <h3>Deprecated <b>Sack</b> method <b>create_cmdline_repo()</b></h3>
<p>The method will be removed since <b>Sack.add_cmdline_package()</b> creates cmdline repository automatically.</p>
<p>The method will be dropped after 2015-06-23 AND no sooner than in 0.5.8.</p> <h3>Changes in 0.5.4</h3> <h3>Python bindings</h3> <h3>Goal: <b>install()</b> takes a new optional parameter</h3>
<p>If the <b>optional</b> parameter is set to <b>True</b>, hawkey silently skips packages that can not be installed.</p> <h3>Changes in 0.5.5</h3> <h3>Core</h3> <h3>Renamed <b>hy_sack_load_yum_repo</b> to <b>hy_sack_load_repo</b></h3>
<p>Hawkey is package manager agnostic and the <b>yum</b> phrase could be misleading.</p>
<p>The function will be dropped after 2015-10-27 AND no sooner than in 0.5.8.</p> <h3>Python bindings</h3> <h3>Sack method <i>load_yum_repo</i> has been renamed to <b>Sack.load_repo()</b></h3>
<p>Hawkey is package manager agnostic and the <b>yum</b> phrase could be misleading.</p>
<p>The method will be dropped after 2015-10-27 AND no sooner than in 0.5.8.</p> <h3>Changes in 0.5.7</h3> <h3>Python bindings</h3> <h3>Package: file attribute is represented by list of Unicode objects</h3> <h3>Sack: <i>list_arches</i> method returns list of Unicode objects</h3> <h3>Changes in 0.5.9</h3> <h3>Core</h3> <h3>Deprecated <b>hy_goal_req_has_distupgrade()</b>, <b>hy_goal_req_has_erase()</b> and <b>hy_goal_req_has_upgrade()</b> functions</h3>
<p>To make your code compile in 0.5.9 without changing functionality, change:</p> 
<pre>hy_goal_req_has_distupgrade_all(goal)
hy_goal_req_has_erase(goal)
hy_goal_req_has_upgrade_all(goal)
</pre>
<p>to:</p> 
<pre>hy_goal_has_actions(goal, HY_DISTUPGRADE_ALL)
hy_goal_has_actions(goal, HY_ERASE)
hy_goal_has_actions(goal, HY_UPGRADE_ALL)
</pre>
<p>respectively</p> <h3>Python bindings</h3> <h3>Deprecated Goal methods <b>Goal.req_has_distupgrade_all()</b>, <b>Goal.req_has_erase()</b> and <b>Goal.req_has_upgrade_all()</b></h3>
<p>To make your code compatible with hawkey 0.5.9 without changing functionality, change:</p> 
<pre>goal.req_has_distupgrade_all()
goal.req_has_erase()
goal.req_has_upgrade_all()
</pre>
<p>to:</p> 
<pre>goal.actions &amp; hawkey.DISTUPGRADE_ALL
goal.actions &amp; hawkey.ERASE
goal.actions &amp; hawkey.UPGRADE_ALL
</pre>
<p>respectively</p> <h3>Changes in 0.6.2</h3> <h3>Core</h3>
<p>The <b>hy_advisory_get_filenames()</b> API call, the corresponding Python property <b>filenames</b> of class <b>Advisory</b> are removed. Instead, iterate over <b>hy_advisory_get_packages()</b> with <b>hy_advisorypkg_get_string()</b> and <b>HY_ADVISORYPKG_FILENAME</b>. No known hawkey API consumers were using this call.</p>
<p>Hawkey now has a dependency on GLib. Aside from the above <b>hy_advisory_get_filenames()</b> call, the Python API is fully preserved. The C API has minor changes, but the goal is to avoid causing a significant amount of porting work for existing consumers.</p>
<p>The <b>hy_package_get_files</b> API call now returns a <b>char **</b>, allocated via <i>g_malloc</i>. Free with <i>g_strfreev</i>.</p>
<p>The <b>HyStringArray</b> type is removed, as nothing now uses it.</p>
<p><b>HyPackageList</b> is now just a <b>GPtrArray</b>, though the existing API is converted into wrappers. Notably, this means you can now use <b>g_ptr_array_unref()</b>.</p> <h3>Python bindings</h3>
<p>Aside from the one change below, the Python bindings should be unaffected by the C API changes.</p> <h3>Advisory: The <b>filename</b> property is removed along with the C API</h3> <h2>FAQ</h2> <h3>Contents</h3> <dl> 
<dt>•</dt> 
<dd>FAQ</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Getting Started</dd>
</dl> <ul> <li>How do I build it?</li> <li>Are there examples using hawkey?</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Using Hawkey</dd>
</dl> <ul> <li>How do I obtain the repo metadata files to feed to Hawkey?</li> <li>Why is a tool to do the downloads not integrated into Hawkey?</li>
</ul>
<h3>Getting Started</h3> <h3>How do I build it?</h3>
<p>See the README &lt;https://github.com/akozumpl/hawkey/tree/master/README.rst&gt;.</p> <h3>Are there examples using hawkey?</h3>
<p>Yes, look at:</p> <ul> <li>unit tests &lt;https://github.com/akozumpl/hawkey/tree/master/tests&gt;</li> <li>The Hawkey Testing Hack &lt;https://github.com/akozumpl/hawkey/blob/master/src/hth.c&gt;</li> <li>a more complex example is DNF &lt;https://github.com/akozumpl/dnf/&gt;, the Yum fork using hawkey for backend.</li>
</ul><h3>Using Hawkey</h3> <h3>How do I obtain the repo metadata files to feed to Hawkey?</h3>
<p>It is entirely up to you. Hawkey does not provide any means to do this automatically, for instance from your <i>/etc/yum.repos.d</i> configuration. Use or build tools to do that. For instance, both Yum and DNF deals with the same problem and inside they employ urlgrabber &lt;http://urlgrabber.baseurl.org/&gt; to fetch the files. A general solution if you work in C is for instance libcurl &lt;http://libcurl.org/&gt;. If you are building a nice downloading library that integrates well with hawkey, let us know.</p> <h3>Why is a tool to do the downloads not integrated into Hawkey?</h3>
<p>Because downloading things from remote servers is a differnt domain full of its own complexities like HTTPS, parallel downloads, error handling and error recovery to name a few. Downloading is a concern that can be naturally separated from other parts of package metadata managing.</p> <h2>PYTHON-HAWKEY TUTORIAL</h2> <h3>Contents</h3> <dl> 
<dt>•</dt> 
<dd>python-hawkey Tutorial</dd>
</dl> <ul> <li>Setup</li> <li>The Sack Object</li> <li>Loading RPMDB</li> <li>Loading Repositories</li> <li>Case for Loading the Filelists</li> <li>Building and Reusing the Repo Cache</li> <li>Queries</li> <li>Resolving things with Goals</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Selector Installs</dd>
</dl>
<p><b>Important:</b></p> <p>Please consult every usage of the library with python-hawkey Reference Manual to be sure what are you doing. The examples mentioned here are supposed to be as simple as possible and may ignore some minor corner cases.</p><h3>Setup</h3>
<p>First of, make sure hawkey is installed on your system, this should work from your terminal:</p> 
<pre>&gt;&gt;&gt; import hawkey
</pre>
<h3>The Sack Object</h3>
<p><i>Sack</i> is an abstraction for a collection of packages. Sacks in hawkey are toplevel objects carrying much of hawkey's of functionality. You'll want to create one:</p> 
<pre>&gt;&gt;&gt; sack = hawkey.Sack()
&gt;&gt;&gt; len(sack)
0
</pre>
<p>Initially, the sack contains no packages.</p> <h3>Loading RPMDB</h3>
<p>hawkey is a lib for listing, querying and resolving dependencies of <i>packages</i> from <i>repositories</i>. On most linux distributions you always have at least <i>the</i> <i>system repo</i> (in Fedora it is the RPM database). To load it:</p> 
<pre>&gt;&gt;&gt; sack.load_system_repo()
&gt;&gt;&gt; len(sack)
1683
</pre>
<p>Hawkey always knows the name of every repository. The system repository is always set to <b>hawkey.SYSTEM_REPO_NAME</b>. and the client is responsible for naming the available repository metadata.</p> <h3>Loading Repositories</h3>
<p>Let's be honest here: all the fun in packaging comes from packages you haven't installed yet. Information about them, their <i>metadata</i>, can be obtained from different sources and typically they are downloaded from an HTTP mirror (another possibilities are FTP server, NFS mount, DVD distribution media, etc.). Hawkey does not provide any means to discover and obtain the metadata locally: it is up to the client to provide valid readable paths to the repository metadata XML files. Structures used for passing the information to hawkey are the hawkey <b>Repos</b>. Suppose we somehow obtained the metadata and placed it in <b>/home/akozumpl/tmp/repodata</b>. We can then load the metadata into hawkey:</p> 
<pre>&gt;&gt;&gt; path = &quot;/home/akozumpl/tmp/repodata/%s&quot;
&gt;&gt;&gt; repo = hawkey.Repo(&quot;experimental&quot;)
&gt;&gt;&gt; repo.repomd_fn = path % &quot;repomd.xml&quot;
&gt;&gt;&gt; repo.primary_fn = path % &quot;f7753a2636cc89d70e8aaa1f3c08413ab78462ca9f48fd55daf6dedf9ab0d5db-primary.xml.gz&quot;
&gt;&gt;&gt; repo.filelists_fn = path % &quot;0261e25e8411f4f5e930a70fa249b8afd5e86bb9087d7739b55be64b76d8a7f6-filelists.xml.gz&quot;
&gt;&gt;&gt; sack.load_repo(repo, load_filelists=True)
&gt;&gt;&gt; len(sack)
1685
</pre>
<p>The number of packages in the Sack will increase by the number of packages found in the repository (two in this case, it is an experimental repo after all).</p> <h3>Case for Loading the Filelists</h3>
<p>What the <b>load_filelists=True</b> argument to <b>load_repo()</b> above does is instruct hawkey to process the <b>&lt;hash&gt;filelists.xml.gz</b> file we passed in and which contains structured list of absolute paths to all files of all packages within the repo. This information can be used for two purposes:</p> <ul> <li>Finding a package providing given file. For instance, you need the file <b>/usr/share/man/man3/fprintf.3.gz</b> which is not installed. Consulting filelists (directly or through hawkey) can reveal the file is in the <b>man-pages</b> package.</li> <li>Depsolving. Some packages require concrete files as their dependencies. To know if these are resolvable and how, the solver needs to know what package provides what files.</li>
</ul><p>Some files provided by a package (e.g those in <b>/usr/bin</b>) are always visible even without loading the filelists. Well-behaved packages requiring only those can be thus resolved directly. Unortunately, there are packages that don't behave and it is hard to tell in advance when you'll deal with one.</p>
<p>The strategy for using <b>load_filelists=True</b> is thus:</p> <ul> <li>Use it if you know you'll do resolving (i.e. you'll use <b>Goal</b>).</li> <li>Use it if you know you'll be trying to match files to their packages.</li> <li>Use it if you are not sure.</li>
</ul><h3>Building and Reusing the Repo Cache</h3>
<p>Internally to hold the package information and perform canonical resolving hawkey uses Libsolv &lt;https://github.com/openSUSE/libsolv&gt;. One great benefit this library offers is providing writing and reading of metadata cache files in libsolv's own binary format (files with <b>.solv</b> extension, typically). At a cost of few hundreds of milliseconds, using the solv files reduces repo load times from seconds to tens of milliseconds. It is thus a good idea to write and use the solv files every time you plan to use the same repo for more than one Sack (which is at least every time your hawkey program is run). To do that use <b>build_cache=True</b> with <b>load_repo()</b> and <b>load_system_repo()</b>:</p> 
<pre>&gt;&gt;&gt; sack = hawkey.Sack(make_cache_dir=True)
&gt;&gt;&gt; sack.load_system_repo(build_cache=True)
</pre>
<p>By default, Hawkey creates <b>@System.cache</b> under the <b>/var/tmp/hawkey-&lt;your_login&gt;-&lt;random_hash&gt;</b> directory. This is the hawkey cache directory, which you can always delete later (deleting the cache files in the process). The <b>.solv</b> files are picked up automatically the next time you try to create a hawkey sack. Except for a much higher speed of the operation this will be completely transparent to you:</p>

<pre>&gt;&gt;&gt; s2 = hawkey.Sack()
&gt;&gt;&gt; s2.load_system_repo()
</pre>
<p>By the way, the cache directory (if not set otherwise) also contains a logfile with some boring debugging information.</p> <h3>Queries</h3>
<p>Query is the means in hawkey of finding a package based on one or more criteria (name, version, repository of origin). Its interface is loosely based on Django's QuerySets &lt;https://docs.djangoproject.com/en/1.4/topics/db/queries/&gt;, the main concepts being:</p> <ul> <li>a fresh Query object matches all packages in the Sack and the selection is gradually narrowed down by calls to <b>Query.filter()</b></li> <li>applying a <b>Query.filter()</b> does not start to evaluate the Query, i.e. the Query is lazy. Query is only evaluated when we explicitly tell it to or when we start to iterate it.</li> <li>use Python keyword arguments to <b>Query.filter()</b> to specify the filtering criteria.</li>
</ul><p>For instance, let's say I want to find all installed packages which name ends with <b>gtk</b>:</p> 
<pre>&gt;&gt;&gt; q = hawkey.Query(sack).filter(reponame=hawkey.SYSTEM_REPO_NAME, name__glob='*gtk')
&gt;&gt;&gt; for pkg in q:
...     print str(pkg)
...
NetworkManager-gtk-1:0.9.4.0-9.git20120521.fc17.x86_64
authconfig-gtk-6.2.1-1.fc17.x86_64
clutter-gtk-1.2.0-1.fc17.x86_64
libchamplain-gtk-0.12.2-1.fc17.x86_64
libreport-gtk-2.0.10-3.fc17.x86_64
pinentry-gtk-0.8.1-6.fc17.x86_64
python-slip-gtk-0.2.20-2.fc17.noarch
transmission-gtk-2.50-2.fc17.x86_64
usermode-gtk-1.109-1.fc17.x86_64
webkitgtk-1.8.1-2.fc17.x86_64
xdg-user-dirs-gtk-0.9-1.fc17.x86_64
</pre>
<p>Or I want to find the latest version of all <b>python</b> packages the Sack knows of:</p> 
<pre>&gt;&gt;&gt; q.clear()
&gt;&gt;&gt; q = q.filter(name='python', latest_per_arch=True)
&gt;&gt;&gt; for pkg in q:
...     print str(pkg)
...
python-2.7.3-6.fc17.x86_64
</pre>
<p>You can also test a <b>Query</b> for its truth value. It will be true whenever the query matched at least one package:</p> 
<pre>&gt;&gt;&gt; q = hawkey.Query(sack).filter(file='/boot/vmlinuz-3.3.4-5.fc17.x86_64')
&gt;&gt;&gt; if q:
...     print 'match'
...
match
&gt;&gt;&gt; q = hawkey.Query(sack).filter(file='/booty/vmlinuz-3.3.4-5.fc17.x86_64')
&gt;&gt;&gt; if q:
...     print 'match'
...
&gt;&gt;&gt; if not q:
...     print 'no match'
...
no match
</pre>
<p><b>Note:</b></p> <p>If the Query hasn't been evaluated already then it is evaluated whenever it's length is taken (either via <b>len(q)</b> or <b>q.count()</b>), when it is tested for truth and when it is explicitly evaluated with <b>q.run()</b>.</p><h3>Resolving things with Goals</h3>
<p>Many <b>Sack</b> sessions culminate in a bout of dependency resolving, that is answering a question along the lines of &quot;I have a package X in a repository here, what other packages do I need to install/update to have X installed and all its dependencies recursively satisfied?&quot; Suppose we want to install the RTS game Spring &lt;http://springrts.com/&gt;. First let's locate the latest version of the package in repositories:</p> 
<pre>&gt;&gt;&gt; q = hawkey.Query(sack).filter(name='spring', latest_per_arch=True)
&gt;&gt;&gt; pkg = hawkey.Query(sack).filter(name='spring', latest_per_arch=True)[0]
&gt;&gt;&gt; str(pkg)
'spring-88.0-2.fc17.x86_64'
&gt;&gt;&gt; pkg.reponame
'fedora'
</pre>
<p>Then build the <b>Goal</b> object and tell it our goal is installing the <b>pkg</b>. Then we fire off the libsolv's dependency resolver by running the goal:</p> 
<pre>&gt;&gt;&gt; g = hawkey.Goal(sack)
&gt;&gt;&gt; g.install(pkg)
&gt;&gt;&gt; g.run()
True
</pre>
<p><b>True</b> as a return value here indicates that libsolv could find a solution to our goal. This is not always the case, there are plenty of situations when there is no solution, the most common one being a package should be installed but one of its dependencies is missing from the sack.</p>
<p>The three methods <b>Goal.list_installs()</b>, <b>Goal.list_upgrades()</b> and <b>Goal.list_erasures()</b> can show which packages should be installed/upgraded/erased to satisfy the packaging goal we set out to achieve (the mapping of <b>str()</b> over the results below ensures human readable package names instead of numbers are presented):</p> 
<pre>&gt;&gt;&gt; map(str, g.list_installs())
['spring-88.0-2.fc17.x86_64', 'spring-installer-20090316-10.fc17.x86_64', 'springlobby-0.139-3.fc17.x86_64', 'spring-maps-default-0.1-8.fc17.noarch', 'wxBase-2.8.12-4.fc17.x86_64', 'wxGTK-2.8.12-4.fc17.x86_64', 'rb_libtorrent-0.15.9-1.fc17.x86_64', 'GeoIP-1.4.8-2.1.fc17.x86_64']
&gt;&gt;&gt; map(str, g.list_upgrades())
[]
&gt;&gt;&gt; map(str, g.list_erasures())
[]
</pre>
<p>So what does it tell us? That given the state of the given system and the given repository we used, 8 packages need to be installed, <b>spring-88.0-2.fc17.x86_64</b> itself included. No packages need to be upgraded or erased.</p> <h3>Selector Installs</h3>
<p>For certain simple and commonly used queries we can do installs directly. Instead of executing a query however we instantiate and pass the <b>Goal.install()</b> method a <b>Selector</b>:</p>

<pre>&gt;&gt;&gt; g = hawkey.Goal(sack)
&gt;&gt;&gt; sltr = hawkey.Selector(sack).set(name='emacs-nox')
&gt;&gt;&gt; g.install(select=sltr)
&gt;&gt;&gt; g.run()
True
&gt;&gt;&gt; map(str, g.list_installs())
['spring-88.0-2.fc17.x86_64', 'spring-installer-20090316-10.fc17.x86_64', 'springlobby-0.139-3.fc17.x86_64', 'spring-maps-default-0.1-8.fc17.noarch', 'wxBase-2.8.12-4.fc17.x86_64', 'wxGTK-2.8.12-4.fc17.x86_64', 'rb_libtorrent-0.15.9-1.fc17.x86_64', 'GeoIP-1.4.8-2.1.fc17.x86_64']
&gt;&gt;&gt; len(g.list_upgrades())
0
&gt;&gt;&gt; len(g.list_erasures())
0
</pre>
<p>Notice we arrived at the same result as before, when a query was constructed and iterated first. What <b>Selector</b> does when passed to <b>Goal.install()</b> is tell hawkey to examine its settings and without evaluating it as a <b>Query</b> it instructs libsolv to find <i>the best matching package</i> for it and add that for installation. It saves user some decisions like which version should be installed or what architecture (this gets very relevant with multiarch libraries).</p>
<p>So Selectors usually only install a single package. If you mean to install <i>all</i> <i>packages</i> matching an arbitrarily complex query, just use the method describe above:</p> 
<pre>&gt;&gt;&gt; map(goal.install, q)
</pre>
<h2>PYTHON-HAWKEY REFERENCE MANUAL</h2> <h3>Contents</h3> <dl> 
<dt>•</dt> 
<dd>python-hawkey Reference Manual</dd>
</dl> <ul> <li>Introduction</li> <li>Contents</li>
</ul>
<h3>Introduction</h3>
<p>This reference manual describes Python API to the library. For a quick start take a look at python-hawkey Tutorial. To be sure that you are familiar with our deprecation policy, see API Changes.</p>
<p><b>Note:</b></p> <p>The API consists of exactly those elements described in this document, items not documented here can change from release to release. Opening a bugzilla &lt;https://bugzilla.redhat.com/enter_bug.cgi?product=Fedora&amp;component=hawkey&gt; if certain needed functionality is not exposed is the right thing to do.</p><p><b>Warning:</b></p> <p>The manual is not complete yet - the features are being added incrementally these days.</p><h3>Contents</h3>
<p>API Documentation Contents</p> <h3>Sack---The fundamental hawkey structure</h3> <dl> 
<dt><b>class hawkey.Sack</b></dt> 
<dd>Instances of <b>hawkey.Sack</b> represent collections of packages. An application typically needs at least one instance because it provides much of the hawkey's functionality. <p><b>Warning:</b></p> </dd>
</dl> <p>Any package instance is not supposed to work interchangeably between <b>hawkey.Query</b>, <b>hawkey.Selector</b> or <b>hawkey.Goal</b> created from different <b>hawkey.Sack</b>. Usually for common tasks there is no need to initialize two or more <i>Sacks</i> in your program. Sacks cannot be deeply copied.</p>
<dl> 
<dt><b>cache_dir</b></dt> 
<dd>A read-only string property giving the path to the location where a metadata cache is stored.</dd>
</dl>

<dl> 
<dt><b>installonly</b></dt> 
<dd>A write-only sequence of strings property setting the provide names of packages that should only ever be installed, never upgraded.</dd>
</dl>

<dl> 
<dt><b>installonly_limit</b></dt> 
<dd>A write-only integer property setting how many installonly packages with the same name are allowed to be installed concurrently. If <b>0</b>, any number of packages can be installed.</dd>
</dl>

<dl> 
<dt><b>__init__(cachedir=_CACHEDIR, arch=_ARCH, rootdir=_ROOTDIR, pkgcls=hawkey.Package, pkginitval=None, make_cache_dir=False, logfile=_LOGFILE)</b></dt> 
<dd>Initialize the sack with a default cache directory, log file location set to <b>hawkey.log</b> in the cache directory, an automatically detected architecture and the current root (<b>/</b>) as an installroot. The cache is disabled by default. <p><i>cachedir</i> is a string giving a path of a cache location.</p> <p><i>arch</i> is a string specifying an architecture.</p> <p><i>rootdir</i> is a string giving a path to an installroot.</p> <p><i>pkgcls</i> is a class of packages retrieved from the sack. The class' <b>__init__</b> method must accept two arguments. The first argument is a tuple of the sack and the ID of the package. The second argument is the <i>pkginitval</i> argument. <i>pkginitval</i> cannot be <b>None</b> if <i>pkgcls</i> is specified.</p> <p><i>make_cache_dir</i> is a boolean that specifies whether the cache should be used to speedup loading of repositories or not (see Building and Reusing the Repo Cache).</p> <p><i>logfile</i> is a string giving a path of a log file location.</p> </dd>
</dl>

<dl> 
<dt><b>__len__()</b></dt> 
<dd>Returns the number of the packages loaded into the sack.</dd>
</dl>

<dl> 
<dt><b>add_cmdline_package(filename)</b></dt> 
<dd>Add a package to a command line repository and return it. The package is specified as a string <i>filename</i> of an RPM file. The command line repository will be automatically created if doesn't exist already. It could be referenced later by <b>hawkey.CMDLINE_REPO_NAME</b> name.</dd>
</dl>

<dl> 
<dt><b>add_excludes(packages)</b></dt> 
<dd>Add a sequence of packages that cannot be fetched by Queries nor Selectors.</dd>
</dl>

<dl> 
<dt><b>add_includes(packages)</b></dt> 
<dd>Add a sequence of the only packages that can be fetched by Queries or Selectors. <p>This is the inverse operation of <b>add_excludes()</b>. Any package that is not in the union of all the included packages is excluded. This works in conjunction with exclude and doesn't override it. So, if you both include and exclude the same package, the package is considered excluded no matter of the order.</p> </dd>
</dl>

<dl> 
<dt><b>disable_repo(name)</b></dt> 
<dd>Disable the repository identified by a string <i>name</i>. Packages in that repository cannot be fetched by Queries nor Selectors.</dd>
</dl>

<dl> 
<dt><b>enable_repo(name)</b></dt> 
<dd>Enable the repository identified by a string <i>name</i>. Packages in that repository can be fetched by Queries or Selectors.</dd>
</dl>
<p><b>Warning:</b></p> <p>Execution of <b>add_excludes()</b>, <b>add_includes()</b>, <b>disable_repo()</b> or <b>enable_repo()</b> methods could cause inconsistent results in previously evaluated <b>Query</b>, <b>Selector</b> or <b>Goal</b>. The rule of thumb is to exclude/include packages, enable/disable repositories at first and then do actual computing using <b>Query</b>, <b>Selector</b> or <b>Goal</b>. For more details see developer discussion &lt;https://github.com/rpm-software-management/hawkey/pull/87&gt;.</p>
<dl> 
<dt><b>evr_cmp(evr1, evr2)</b></dt> 
<dd>Compare two EVR strings and return a negative integer if <i>evr1</i> &lt; <i>evr2</i>, zero if <i>evr1</i> == <i>evr2</i> or a positive integer if <i>evr1</i> &gt; <i>evr2</i>.</dd>
</dl>

<dl> 
<dt><b>get_running_kernel()</b></dt> 
<dd>Detect and return the package of the currently running kernel. If the package cannot be found, <b>None</b> is returned.</dd>
</dl>

<dl> 
<dt><b>list_arches()</b></dt> 
<dd>List strings giving all the supported architectures.</dd>
</dl>

<dl> 
<dt><b>load_system_repo(repo=None, build_cache=False)</b></dt> 
<dd>Load the information about the packages in the system repository (in Fedora it is the RPM database) into the sack. This makes the dependency solving aware of the already installed packages. The system repository is always set to <b>hawkey.SYSTEM_REPO_NAME</b>. The information is not written to the cache by default. <p><i>repo</i> is an optional <b>Repo</b> object that represents the system repository. The object is updated during the loading.</p> <p><i>build_cache</i> is a boolean that specifies whether the information should be written to the cache (see Building and Reusing the Repo Cache).</p> </dd>
</dl>

<dl> 
<dt><b>load_repo(repo, build_cache=False, load_filelists=False, load_presto=False, load_updateinfo=False)</b></dt> 
<dd>Load the information about the packages in a <b>Repo</b> into the sack. This makes the dependency solving aware of these packages. The information is not written to the cache by default. <p><i>repo</i> is the <b>Repo</b> object to be processed. At least its <b>Repo.repomd_fn</b> must be set. If the cache has to be updated, <b>Repo.primary_fn</b> is needed too. Some information about the loading process and some results of it are written into the internal state of the repository object.</p> <p><i>build_cache</i> is a boolean that specifies whether the information should be written to the cache (see Building and Reusing the Repo Cache).</p> <p><i>load_filelists</i>, <i>load_presto</i> and <i>load_updateinfo</i> are booleans that specify whether the <b>Repo.filelists_fn</b>, <b>Repo.presto_fn</b> and <b>Repo.updateinfo_fn</b> files of the repository should be processed. These files may contain information needed for dependency solving, downloading or querying of some packages. Enable it if you are not sure (see Case for Loading the Filelists).</p> </dd>
</dl>
<h3>Error handling</h3>
<p>When an error or an unexpected event occurs during a Hawkey routine, an exception is raised:</p> <ul> <li>if it is a general error that could be common to other Python programs, one of the standard Python built-in exceptions is raised. For instance, <b>IOError</b> and <b>TypeError</b> can be raised from Hawkey.</li> <li>programming errors within Hawkey that cause unexpected or invalid states raise the standard <b>AssertionError</b>. These should be reported as bugs against Hawkey.</li> <li>programming errors due to incorrect use of the library usually produce <b>hawkey.ValueException</b> or one of its subclasses, <b>QueryException</b> (poorly formed Query) or <b>ArchException</b> (unrecognized architecture).</li> <li>sometimes there is a close call between blaming the error on an input parameter or on something else, beyond the programmer's control. <b>hawkey.RuntimeException</b> is generally used in this case.</li> <li><b>hawkey.ValidationException</b> is raised when a function call performs a preliminary check before proceeding with the main operation and this check fails.</li>
</ul><p>The class hierarchy for Hawkey exceptions is:</p> 
<pre>+-- hawkey.Exception
     +-- hawkey.ValueException
     |    +-- hawkey.QueryException
     |    +-- hawkey.ArchException
     +-- hawkey.RuntimeException
     +-- hawkey.ValidationException
</pre>
<h3>Module level constants</h3> <dl> 
<dt><b>hawkey.CMDLINE_REPO_NAME</b></dt> 
<dd>The string name of the command line repository.</dd>
</dl><dl> 
<dt><b>hawkey.SYSTEM_REPO_NAME</b></dt> 
<dd>The string name of the system repository.</dd>
</dl><h3>Repositories</h3> <dl> 
<dt><b>class hawkey.Repo</b></dt> 
<dd>Instances of <b>hawkey.Repo</b> point to metadata of packages that are available to be installed. The metadata are expected to be in the &quot;rpm-md&quot; format. librepo &lt;https://github.com/Tojaj/librepo&gt; may help you with downloading the required files.</dd>
</dl> <dl> 
<dt><b>cost</b></dt> 
<dd>An integer specifying a relative cost of accessing this repository. This value is compared when the priorities of two repositories are the same. The repository with <i>the lowest cost</i> is picked. It is useful to make the library prefer on-disk repositories to remote ones.</dd>
</dl>

<dl> 
<dt><b>filelists_fn</b></dt> 
<dd>A valid string path to the readable &quot;filelists&quot; XML file if set.</dd>
</dl>

<dl> 
<dt><b>name</b></dt> 
<dd>A string name of the repository.</dd>
</dl>

<dl> 
<dt><b>presto_fn</b></dt> 
<dd>A valid string path to the readable &quot;prestodelta.xml&quot; (also called &quot;deltainfo.xml&quot;) file if set.</dd>
</dl>

<dl> 
<dt><b>primary_fn</b></dt> 
<dd>A valid string path to the readable &quot;primary&quot; XML file if set.</dd>
</dl>

<dl> 
<dt><b>priority</b></dt> 
<dd>An integer priority value of this repository. If there is more than one candidate package for a particular operation, the one from the repository with <i>the lowest priority</i> value is picked, possibly despite being less convenient otherwise (e.g. by being a lower version).</dd>
</dl>

<dl> 
<dt><b>repomd_fn</b></dt> 
<dd>A valid string path to the readable &quot;repomd.xml&quot; file if set.</dd>
</dl>

<dl> 
<dt><b>updateinfo_fn</b></dt> 
<dd>A valid string path to the readable &quot;updateinfo.xml&quot; file if set.</dd>
</dl>

<dl> 
<dt><b>__init__(name)</b></dt> 
<dd>Initialize the repository with empty <b>repomd_fn</b>, <b>primary_fn</b>, <b>filelists_fn</b> and <b>presto_fn</b>. The priority and the cost are set to <b>0</b>. <p><i>name</i> is a string giving the name of the repository. The name should not be equal to <b>hawkey.SYSTEM_REPO_NAME</b> nor <b>hawkey.CMDLINE_REPO_NAME</b></p> </dd>
</dl>
<p>Indices:</p> <dl> 
<dt>•</dt> 
<dd>Index</dd>
</dl><h2>DESIGN RATIONALE</h2> <h3>Selectors are not Queries</h3>
<p>Since both a Query and a Selector work to limit the set of all Sack's packages to a subset, it can be suggested the two concepts should be the same and e.g. Queries should be used for Goal specifications instead of Selectors:</p> 
<pre>// create sack, goal, ...
HyQuery q = hy_query_create(sack);
hy_query_filter(q, HY_PKG_NAME, HY_EQ, &quot;anaconda&quot;)
hy_goal_install_query(q)
</pre>
<p>This arrangment was in fact used in hawkey prior to version 0.3.0, just because Queries looked like a convenient structure to hold this kind of information. It was unfortunately confusing for the programmers: notice how evaluating the Query <b>q</b> would generally produce several packages (<b>anaconda</b> for different architectures and then different versions) but somehow when the same Query is passed into the goal methods it always results in up to one pacakge selected for the operation. This is a principal discrepancy. Further, Query is universal and allows one to limit the package set with all sorts of criteria, matched in different ways (substrings, globbing, set operation) while Selectors only support few. Finally, while a fresh Query with no filters applied corresponds to all packages of the Sack, a fresh Selector with no limits set is of no meaning.</p>
<p>An alternative to introducing a completely different concept was adding a separate constructor function for Query, one that would from the start designate the Query to only accept settings compatible with its purpose of becoming the selecting element in a Goal operation (in Python this would probably be implemented as a subclass of Query). But that would break client's assumptions about Query (the unofficial C++ FAQ &lt;http://www.parashift.com/c++-faq/circle-ellipse.html&gt; takes up the topic).</p>
<p><i>Implementation note</i>: Selectors reflect the kind of specifications that can be directly translated into Libsolv jobs, without actually searching for a concrete package to put there. In other words, Selectors are specifically designed not to iterate over the package data (with exceptions, like glob matching) like Queries do. While Hawkey mostly aims to hide any twists and complexities of the underlying library, in this case the combined reasons warrant a concession.</p>
<p>Indices and tables</p> <ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>Aleš Kozumplík</p> <h2>Copyright</h2>
<p>2012-2015, Red Hat, Licensed under GPLv2+</p>
