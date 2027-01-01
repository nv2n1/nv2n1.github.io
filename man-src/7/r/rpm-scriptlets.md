---
title: "rpm-scriptlets(7)"
name: "rpm-scriptlets"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rpm-scriptlets/"
description: "rpm-scriptlets – RPM transaction scriptlets"
---

<p>rpm-scriptlets – RPM transaction scriptlets</p> <h2>SYNOPSIS</h2>
<p>%SCRIPT [options] [NAME] [body]</p><p>%TRIGGER [options] [NAME] -- TRIGGERCOND ... [body]</p><p>%FILETRIGGER [options] [filetrigger-options] [NAME] -- PATHPREFIX ... [body]</p><h2>DESCRIPTION</h2>
<p>RPM supports running arbitrary programs at various pre-determined stages of a package's lifetime, such as after installation, just before uninstall or when another package is installed or updated in <i>transactions</i>. These programs are called <i>scriptlets</i> and the places where they run are called <i>slots</i>.</p>
<p>There are three main types of scriptlets:</p>
<ul> <li><b>Scripts</b> are unconditionally invoked at their predetermined slots in a transaction.</li> <li><b>Triggers</b> are conditionally invoked when their specified <i>trigger condition</i> matches other packages on the installed system or in a transaction.</li> <li><b>File triggers</b> are conditionally invoked when their specified <i>path prefix</i> matches other files on the installed system or in a transaction.</li>
</ul>
<p>By default, scriptlets are executed with the <i>/bin/sh</i> shell, but this can be overridden (see <b>OPTIONS</b>). Typically a scriptlet has a body for the interpreter to execute, but the interpreter can also be a standalone, special-purpose program, in which case the scriptlet body may be omitted. The scriptlet interpreter dependency is automatically added by RPM, but other dependencies to tools used by scriptlets must be manually added in the spec.</p>
<p>Scriptlets cannot be interactive, and should not rely on their output to be seen by users.</p> <h2>ARGUMENTS</h2>
<p><i>NAME</i></p>
<p>The name of the subpackage the scriptlet is associated with, within the spec file. If omitted, the main package is assumed. See <b>rpm-spec</b>(5) for details.</p>
<p><i>TRIGGERCOND</i></p>
<p>A trigger condition is a name of a package, optionally followed by a version range: <i>NAME</i> [<i>op</i> <i>EVR</i>] where <i>op</i> is one of <b>&lt;</b>, <b>&lt;=</b>, <b>=</b>, <b>&gt;=</b> or <b>&gt;</b> and <i>EVR</i> is an <b>rpm-version</b>(7) label. For example, <b>glibc &lt; 2.40</b>.</p>
<p><i>PATHPREFIX</i></p>
<p>A path prefix on which the file trigger is triggered on. The prefix must be a complete path of its own, typically a directory whose contents the trigger is interested in, e.g. <i>/usr/lib</i>.</p> <h2>OPTIONS</h2>
<p><b>-e</b></p>
<p>Perform runtime <b>rpm-macros</b>(7) expansion on the scriptlet before executing it.</p><p>Note that macros intended to be runtime expanded generally need to be escaped in specs to avoid buildtime expansion.</p> <p><b>-n</b></p>
<p>Interpret <i>NAME</i> as a full package name.</p>
<p><b>-p</b> <i>EXECUTABLE</i></p>
<p>Execute the scriptlet using <i>EXECUTABLE</i> as the interpreter.</p><p>As a special case, specifying <b>&lt;lua&gt;</b> as the <i>EXECUTABLE</i> invokes the embedded Lua interpreter. The various special behaviors of such scriplets are documented in the <b>rpm-lua</b>(7) manual.</p> <p><b>-q</b></p>
<p>Perform <b>rpm-queryformat</b>(7) on the package header, using the scriptlet as the format.</p><p>Note the need to escape things that look like macros, and constructs that are special to the shell, such as <b>{}</b> and <b>[]</b>.</p> <h2>FILETRIGGER OPTIONS</h2>
<p><b>-P</b> <i>NUMBER</i></p>
<p>Priority of the trigger, among the other file triggers of the same kind. The default priority of file triggers is 100000. A larger priority means earlier execution.</p> <h2>SCRIPTS</h2>
<p><b>%</b><i>SCRIPT</i> [options] [<i>NAME</i>] <br/> [body]</p>
<p>Scripts execute unconditionally at their pre-determined slots in a transaction.</p>
<p>Scripts receive one argument (<b>$1</b>), which contains the number of installed instances of the package when the operation on the package containing the executing script completes. RPM performs upgrades as two separate but related operations: install of the new version, and erase of the old version. This can be used to differentiate install, erase and upgrade/downgrade from each other: the argument is <b>1</b> on initial install, and <b>0</b> on final removal. Otherwise it's an upgrade/downgrade (or parallel install).</p>
<p>The scripts of a package can be examined with a <b>rpm -q --scripts</b> query.</p> <h3>Package scripts</h3>
<p>Package scripts execute before and after the main operation (install/remove etc.) of the package inside a transaction.</p>
<p>Package scripts should only be used for actions that are fundamentally package specific. Domain specific registries, databases, caches and such are much better handled centrally by file triggers. Similarly, user and group creation should be handled by <b>rpm-sysusers</b>(7), rather than scripting them.</p>
<p><b>%pre</b></p>
<p>Executed just before unpacking the contents of the package. Non-zero exit prevents the installation of the containing package.</p>
<p><b>%post</b></p>
<p>Executed just after unpacking the contents of the package.</p>
<p><b>%preun</b></p>
<p>Executed just before removing the contents of the package. Non-zero exit prevents the uninstallation of the containing package.</p>
<p><b>%postun</b></p>
<p>Executed just after removing the contents of the package.</p>
<p><b>%verify</b></p>
<p>Executed when a package is verified using <b>rpm --verify</b>.</p><p>Unlike all the other scriptlet types, <b>%verify</b> never executes as a part of install/erase etc. operations.</p> <h3>Transaction scripts</h3>
<p>Transaction scripts run before and after all the other package level operations (install/remove etc.) in a transaction.</p>
<p>When multiple transaction scripts for a given slot are present in a transaction, they are executed in the order of their install/removal order within the transaction.</p>
<p><b>%pretrans</b></p>
<p>Executed just before an install/update/reinstall transaction on the containing package starts.</p><p>No files from the transaction have been installed or removed yet. That is, in a fresh installation to an empty system root, there are no files around and no interpreter to run, so the only interpreter that can be reliably used in this slot is the embedded <b>rpm-lua</b>(7) interpreter.</p>
<p>Non-zero exit prevents the installation of the containing package.</p>
<p>This is a very special and a dangerous slot, and is best avoided.</p> <p><b>%posttrans</b></p>
<p>Executed just after an install/update/reinstall transaction on the containing package finishes.</p><p>All files from the transaction have been installed or removed at this point.</p> <p><b>%preuntrans</b></p>
<p>Executed just before an uninstall/updated-from transaction on the containing package starts.</p>
<p><b>%postuntrans</b></p>
<p>Executed just after an uninstall/updated-from transaction on the containing package finishes.</p> <h2>TRIGGERS</h2>
<p><b>%</b><i>TRIGGER</i> [options] [<i>NAME</i>] <b>--</b> <i>TRIGGERCOND</i> ... <br/> [body]</p>
<p>Triggers are package scriptlets that are set off by changes to other packages. Unlike scripts, triggers are only executed when their <i>trigger condition</i> is satisfied. Besides just reacting to changes to other packages, they are often used for version specific migration tasks.</p>
<p>A trigger scriptlet may have more than one condition, and any of them matching sets off the trigger. A trigger will only run once even if there are multiple packages setting it off.</p>
<p>Triggers receive one argument (<b>$1</b>), which contains the number of installed instances of the <i>triggered package</i> (ie. the package containing the trigger scriptlet) when the operation has completed. In addition, triggers receive a second argument (<b>$2</b>), which contains the number of installed instaces of the <i>triggering package</i> (ie. the package that set off the trigger).</p>
<p>The triggers of a package can be examined with a <b>rpm -q --triggers</b> query.</p>
<p><b>%triggerprein</b></p>
<p>Executed just before the installation of a triggering package.</p>
<p><b>%triggerin</b></p>
<p>Executed just after the installation of a triggering package.</p>
<p><b>%triggerun</b></p>
<p>Executed just before the removal of a triggering package.</p>
<p><b>%triggerpostun</b></p>
<p>Executed just after the removal of a triggering package.</p> <h2>FILE TRIGGERS</h2>
<p><b>%</b><i>FILETRIGGER</i> [options] [filetrigger-options] [<i>NAME</i>] <b>--</b> <i>PATHPREFIX</i> ... <br/> [body]</p>
<p>File triggers are scriptlets that are set off by changes to files, ie. triggers whose trigger condition is path-based. File triggers are used to centralize script patterns that repeat across multiple packages, such as registering domain-specific files into databases or updating system-wide caches.</p>
<p>File triggers receive the matching paths via standard input, one per line.</p>
<p>Like triggers, they receive one argument (<b>$1</b>), which contains the number of installed instances of the <i>triggered package</i> (ie. the package containing the file trigger scriptlet) when the operation has completed.</p>
<p>In addition, <b>Package File Triggers</b> receive a second argument (<b>$2</b>), which contains the number of installed instances of the the <i>triggering package</i> (ie. the package which set off the trigger).</p>
<p>The file triggers of a package can be examined with a <b>rpm -q --filetriggers</b> query.</p> <h3>Package File Triggers</h3>
<p>Package file triggers execute once per each triggering package.</p>
<p><b>%filetriggerin</b></p>
<p>Executed just after the installation of each triggering package.</p>
<p><b>%filetriggerun</b></p>
<p>Executed just before the removal of each triggering package.</p>
<p><b>%filetriggerpostun</b></p>
<p>Executed just after the removal of each triggering package.</p><p>Note: not executed when the package containing the trigger is removed.</p> <h3>Transaction File Triggers</h3>
<p>Transaction file triggers only execute once per transaction, regardless of how many packages triggered it.</p>
<p><b>%transfiletriggerin</b></p>
<p>Executed once at the end of a transaction, for all matching installed files (ie. from the transaction or previously installed).</p>
<p><b>%transfiletriggerun</b></p>
<p>Executed once at the start of a transaction, for all matching removed files.</p>
<p><b>%transfiletriggerpostun</b></p>
<p>Executed once at the end of a transaction if there were matching removed files.</p><p>Note: the list of triggering files is not available in this slot.</p> <h2>EXECUTION ORDER</h2>
<p>The relative execution order of scriptlets within a transaction for a single package upgrade is as follows. <i>new</i> refers to a newly installed package version, <i>old</i> refers to the already installed package version to be replaced by <i>new</i>, <i>rpmdb</i> means installed packages, and <i>any</i> means both <i>rpmdb</i> and the other packages in the current transaction.</p>

<dl> 
<dt>1.</dt> 
<dd><b>%pretrans</b> of <i>new</i></dd> 
<dt>2.</dt> 
<dd><b>%preuntrans</b> of <i>old</i></dd> 
<dt>3.</dt> 
<dd><b>%transfiletriggerun</b> of <i>any</i>, set off by removal of <i>old</i></dd> 
<dt>4.</dt> 
<dd><b>%sysusers</b> of <i>new</i> (implicit)</dd> 
<dt>5.</dt> 
<dd><b>%triggerprein</b> of <i>rpmdb</i>, set off by install of <i>new</i></dd> 
<dt>6.</dt> 
<dd><b>%triggerprein</b> of <i>new</i>, set off by <i>rpmdb</i></dd> 
<dt>7.</dt> 
<dd><b>%pre</b> of <i>new</i></dd> 
<dt>8.</dt> 
<dd>(unpack <i>new</i> files)</dd> 
<dt>9.</dt> 
<dd><b>%filetriggerin</b> of <i>any</i> (high priority), set off by <i>new</i></dd> 
<dt>10.</dt> 
<dd><b>%filetriggerin</b> of <i>new</i> (high priority), set off by <i>any</i></dd> 
<dt>11.</dt> 
<dd><b>%post</b> of <i>new</i></dd> 
<dt>12.</dt> 
<dd><b>%triggerin</b> of <i>rpmdb</i>, set off by <i>new</i></dd> 
<dt>13.</dt> 
<dd><b>%triggerin</b> of <i>new</i>, set off by <i>rpmdb</i></dd> 
<dt>14.</dt> 
<dd><b>%filetriggerin</b> of <i>any</i> (low priority), set off by <i>new</i></dd> 
<dt>15.</dt> 
<dd><b>%filetriggerin</b> of <i>new</i> (low priority), set off by <i>any</i></dd> 
<dt>16.</dt> 
<dd><b>%triggerun</b> of <i>old</i>, set off by <i>rpmdb</i></dd> 
<dt>17.</dt> 
<dd><b>%triggerun</b> of <i>rpmdb</i>, set off by <i>old</i></dd> 
<dt>18.</dt> 
<dd><b>%filetriggerun</b> of <i>old</i> (high priority), set off by <i>any</i></dd> 
<dt>19.</dt> 
<dd><b>%filetriggerun</b> of <i>any</i> (high priority), set off by <i>old</i></dd> 
<dt>20.</dt> 
<dd><b>%preun</b> of <i>old</i></dd> 
<dt>21.</dt> 
<dd><b>%filetriggerun</b> of <i>old</i> (low priority), set off by <i>any</i></dd> 
<dt>22.</dt> 
<dd><b>%filetriggerun</b> of <i>any</i> (low priority), set off by <i>old</i></dd> 
<dt>23.</dt> 
<dd>(erase <i>old</i> files)</dd> 
<dt>24.</dt> 
<dd><b>%filetriggerpostun</b> of <i>new</i> (high priority), set off by <i>any</i></dd> 
<dt>25.</dt> 
<dd><b>%filetriggerpostun</b> of <i>any</i> (high priority), set off by <i>new</i></dd> 
<dt>26.</dt> 
<dd><b>%postun</b> of <i>old</i></dd> 
<dt>27.</dt> 
<dd><b>%filetriggerpostun</b> of <i>new</i> (low priority), set off by <i>any</i></dd> 
<dt>28.</dt> 
<dd><b>%filetriggerpostun</b> of <i>any</i> (low priority), set off by <i>new</i></dd> 
<dt>29.</dt> 
<dd><b>%posttrans</b> of <i>new</i></dd> 
<dt>30.</dt> 
<dd><b>%postuntrans</b> of <i>old</i></dd> 
<dt>31.</dt> 
<dd><b>%transfiletriggerpostun</b> of <i>any</i>, set off by <i>old</i></dd> 
<dt>32.</dt> 
<dd><b>%transfiletriggerin</b> of <i>any</i>, set off by <i>new</i></dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>RPM_INSTALL_PREFIX_</b>​<i>N</i></p>
<p>The <i>N</i>'th install prefix in relocatable packages.</p>
<p><b>RPM_INSTALL_PREFIX</b></p>
<p>Same as <b>RPM_INSTALL_PREFIX0</b>, for legacy compatibility.</p> <h2>EXIT STATUS</h2>
<p>A non-zero exit code from any scriptlet will be reflected as an error in the transaction result code. Additionally, non-zero exit from the various pre-scriptlets (noted above for each such scriptlet) stop further processing related to <i>that package</i>, not the whole transaction.</p>
<p>Scriptlets should be designed to always return with zero exit code, as RPM cannot undo or roll back a transaction.</p>
<p>For example, an exit code of 1 from a <b>%pre</b> script prevents the install/update of that package, but the rest of the transaction will still take place, even if there are missing dependencies.</p> <h2>EXAMPLES</h2> <h3>Example 1. Update /etc/shell on package install/removal</h3> <pre>%post
if [ $1 -eq 1 ]; then
    # Initial install
    grep -q '^/bin/mysh$' /etc/shells || echo '/bin/mysh' &gt;&gt; /etc/shells
fi
%postun
if [ $1 -eq 0 ] ; then
    # Package removal, not upgrade
    sed -i '/^/bin/mysh$/d' /etc/shells
fi</pre> <h3>Example 2. Manage alternatives in a subpackage</h3> <pre>Name: frobber
[...]
%package myimpl
[...]
%post myimpl
update-alternatives --install /usr/bin/frobber \
	frobber /usr/bin/frobber.myimpl 10
%preun myimpl
if [ $1 -eq 0]; then
    # Package removal, not upgrade
    update-alternatives --remove frobber /usr/bin/frobber.myimpl 10
fi</pre> <h3>Example 3. Manage the MIME database</h3> <pre>%transfiletriggerin -- /usr/share/mime
/usr/bin/update-mime-database -n /usr/share/mime &amp;&gt; /dev/null ||:
%transfiletriggerpostun -- /usr/share/mime
/usr/bin/update-mime-database -n /usr/share/mime &amp;&gt; /dev/null ||:</pre> <p>Note that these would go to the package owning the <i>/usr/bin/update-mime-database</i> binary, which then centrally handles all updates to the <i>/usr/share/mime</i> directory. Besides removing the need to have such scriptlets in all packages with such content, it also eliminates the need to have dependencies to the helper binary in all related packages.</p> <h3>Example 4. Enable a systemd preset on upgrade from older version</h3> <pre>Name: my
Version: 3.0
[...]
# On update from 2.x
%triggerun -- my &lt; 3.0-1
if [ -x /usr/bin/systemctl ]; then
    systemctl --no-reload preset mydb-migrate ||:
fi</pre> <h3>Example 5. Execute a program in %pretrans</h3> <pre>%pretrans -p &lt;lua&gt;
if posix.access('/usr/bin/mything', 'x') then
    rpm.execute('/usr/bin/mything')
end</pre> <p>Note that this seemingly simple thing is generally not possible in <b>%pretrans</b> without using <b>-p &lt;lua&gt;</b>, as on the initial install of a system, even <i>/bin/sh</i> is not present at all.</p> <h3>Example 6. Runtime macro expansion</h3> <pre>%post -e
ln -s %{_datadir}/bar/some.ext %%{_libdir}/foo/some.ext</pre> <h3>Example 7. Runtime queryformat expansion for installed filenames</h3> <pre>%post -q
for f in [%%{instfilenames} ]; do
    echo $f
done</pre> <p>The filenames printed by this accurately reflect any file policies from the time of installation, such as <b>--nodocs</b>.</p> <h2>BUGS</h2>
<p>Priority for <b>Transaction File Triggers</b> is not currently implemented.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-lua</b>(7), <b>rpm-sysusers</b>(7), <b>rpm-spec</b>(5)</p>
