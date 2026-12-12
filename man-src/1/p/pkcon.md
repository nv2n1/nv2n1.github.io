---

title: "pkcon(1)"
name: "pkcon"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcon/"
description: "pkcon – PackageKit console client"
---

<p> pkcon &#8211; PackageKit console client </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>pkcon</code> [<code>OPTION</code>&#8230;] [<code>COMMAND</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>This manual page documents briefly the <code>pkcon</code> command. </dd>
<p> <code>pkcon</code> is the command line client for PackageKit.</p>
<h2>COMMANDS</h2>
<p> pkcon knows about the following commands. Depending on the backend in use, not all of them may be available. </p>
<p> backend-details</p>
<dl>
<dd> Print information about the PackageKit backend in use.</dd></dl>
<p> get-roles</p>
<dl>
<dd> List the roles that a transaction can have.</dd></dl>
<p> get-groups</p>
<dl>
<dd> List the available package groups.</dd></dl>
<p> get-filters</p>
<dl>
<dd> List the available filters.</dd></dl>
<p> get-transactions</p>
<dl>
<dd> List known transactions.</dd></dl>
<p> get-time <i>ROLE</i></p>
<dl>
<dd> Print the time that has passed since the last transaction with the given role.</dd></dl>
<p> search [name|details|group|file] <i>DATA</i></p>
<dl>
<dd> Search for a package matching the given data. The search is performed in the package information that is indicated by the first argument: name, details, group or files.</dd></dl>
<p> install <i>PACKAGES</i></p>
<dl>
<dd> Install the given packages from repositories.</dd></dl>
<p> install-local <i>FILES</i></p>
<dl>
<dd> Install the given packages from the local filesystem.</dd></dl>
<p> download <i>DIRECTORY</i> <i>PACKAGES</i></p>
<dl>
<dd> Download the given packages from repositories, and store them in the given directory.</dd></dl>
<p> install-sig <i>TYPE</i> <i>KEY_ID</i> <i>PACKAGE</i></p>
<dl>
<dd> Install a package signature. Only GPG signatures are supported at this time.</dd></dl>
<p> remove <i>PACKAGE</i></p>
<dl>
<dd> Remove the given package.</dd></dl>
<p> update [<i>PACKAGES</i>]</p>
<dl>
<dd> Update the system by installing available updates. If a list of packages is specified, only install updates for these packages.</dd></dl>
<p> refresh [force]</p>
<dl>
<dd> Refresh the cached information about available updates.</dd></dl>
<p> resolve <i>PACKAGE</i></p>
<dl>
<dd> Resolve the given package name and print information about installed or available packages and updates.</dd></dl>
<p> upgrade-system <i>DISTRIBUTION</i> [minimal|default|complete]</p>
<dl>
<dd> Upgrade the system to the given distribution.</dd></dl>
<p> get-updates</p>
<dl>
<dd> List available updates.</dd></dl>
<p> get-distro-upgrades</p>
<dl>
<dd> List available distribution upgrades.</dd></dl>
<p> depends-on <i>PACKAGE</i></p>
<dl>
<dd> List dependencies fo the given package.</dd></dl>
<p> required-by <i>PACKAGE</i></p>
<dl>
<dd> List packages that require the given package.</dd></dl>
<p> get-details <i>PACKAGE</i></p>
<dl>
<dd> Print details about the available or installed package with the given name.</dd></dl>
<p> get-details-local <i>FILE</i></p>
<dl>
<dd> Print details about the local package.</dd></dl>
<p> get-files <i>PACKAGE</i></p>
<dl>
<dd> List the files contained in the given package.</dd></dl>
<p> get-files-local <i>FILE</i></p>
<dl>
<dd> List the files contained in the local package.</dd></dl>
<p> get-update-detail <i>PACKAGE</i></p>
<dl>
<dd> Print the package changelog for the given package.</dd></dl>
<p> get-packages</p>
<dl>
<dd> List all available and installed packages.</dd></dl>
<p> repo-list</p>
<dl>
<dd> List all configured package repositories.</dd></dl>
<p> repo-enable <i>REPOSITORY</i></p>
<dl>
<dd> Enable the given repository.</dd></dl>
<p> repo-disable <i>REPOSITORY</i></p>
<dl>
<dd> Disable the given repository.</dd></dl>
<p> repo-set-data <i>REPOSITORY</i> <i>PARAMETER</i> <i>DATA</i></p>
<dl>
<dd> Set the given parameter to the given value for the repository.</dd></dl>
<p> repo-remove <i>REPOSITORY</i> <i>PARAMETER</i></p>
<dl>
<dd> Removes the repository and optionally any packages installed from it.</dd></dl>
<p> what-provides <i>STRING</i></p>
<dl>
<dd> List packages that provide the given string.</dd></dl>
<p> accept-eula <i>EULA_ID</i></p>
<dl>
<dd> Accept the EULA with the given id.</dd></dl>
<p> get-categories</p>
<dl>
<dd> List available categories.</dd></dl>
<p> repair</p>
<dl>
<dd> Attempt to repair the system package database.</dd></dl>
<p> offline-get-prepared</p>
<dl>
<dd> Print information about the prepared offline update. If no offline update is prepared, exit with an exit code of 1.</dd></dl>
<p> offline-trigger</p>
<dl>
<dd> Trigger an offline update.</dd></dl>
<p> offline-status</p>
<dl>
<dd> Print information about the result of the last offline update.</dd></dl>
<h2>OPTIONS</h2>
<p> The following options can be used to influence the behavior of <code>pkcon</code>. </p>
<p> &#8211;version</p>
<dl>
<dd> Print the program version and exit.</dd></dl>
<p> -h, &#8211;help</p>
<dl>
<dd> Show help options.</dd></dl>
<p> &#8211;help-all</p>
<dl>
<dd> Show all help options.</dd></dl>
<p> &#8211;filter <i>FILTER</i></p>
<dl>
<dd> Set the filter to use.</dd></dl>
<p> -y, &#8211;noninteractive</p>
<dl>
<dd> Install packages without asking for confirmation.</dd></dl>
<p> &#8211;only-download</p>
<dl>
<dd> Prepare the transaction by downloading packages only.</dd></dl>
<p> -n, &#8211;background</p>
<dl>
<dd> Run the command using idle network bandwidth and also using less power.</dd></dl>
<p> -p, &#8211;plain</p>
<dl>
<dd> Print to screen a machine-readable output, rather than using animated widgets.</dd></dl>
<p> -v, &#8211;verbose</p>
<dl>
<dd> Show debugging information.</dd></dl>
<p> -c, &#8211;cache-age <i>AGE</i></p>
<dl>
<dd> Set the maximum acceptable age for cached metadata, in seconds. Use -1 for &#8216;never&#8217;.</dd></dl>
<p> &#8211;allow-untrusted</p>
<dl>
<dd> Allow untrusted packages to be installed.</dd></dl>
<p> &#8211;allow-downgrade</p>
<dl>
<dd> Allow packages to be downgraded during transaction.</dd></dl>
<p> &#8211;allow-reinstall</p>
<dl>
<dd> Allow packages to be reinstalled during transaction.</dd></dl>
<h2>RETURN VALUES</h2>
<p> <code>0</code></p>
<dl>
<dd> Success</dd></dl>
<p> <code>1</code></p>
<dl>
<dd> Failed with miscellaneous internal error.</dd></dl>
<p> <code>3</code></p>
<dl>
<dd> Failed with syntax error, or failed to parse command.</dd></dl>
<p> <code>4</code></p>
<dl>
<dd> Failed as a file or directory was not found.</dd></dl>
<p> <code>5</code></p>
<dl>
<dd> Nothing useful was done.</dd></dl>
<p> <code>6</code></p>
<dl>
<dd> The initial setup failed, e.g. setting the network proxy.</dd></dl>
<p> <code>7</code></p>
<dl>
<dd> The transaction failed, see the detailed error for more information.</dd></dl>
<h2>SEE ALSO</h2>
<p> pkmon (1). </p>
<p> The programs are documented fully on <a rel="nofollow" href="http://www.packagekit.org.">http://www.packagekit.org.</a></p>
<h2>AUTHOR</h2>
<p> This manual page was written by Richard Hughes &lt;richard [at] hughsie.com&gt;.</p>
<h2>AUTHOR</h2>
<p> <code>Richard Hughes</code></p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2007 &#8211; 2013 Richard Hughes </p>
