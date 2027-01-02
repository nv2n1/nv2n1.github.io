---
title: "Rex::Commands::Pkg(3)"
name: "rex-commands-pkg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-pkg/"
description: "Rex::Commands::Pkg – Install/Remove Software packages"
---

<p>Rex::Commands::Pkg – Install/Remove Software packages</p> <h2>DESCRIPTION</h2>
<p>With this module you can install packages and files.</p> <h2>SYNOPSIS</h2>
<pre><code> pkg "somepkg",
   ensure =&gt; "present";
 pkg "somepkg",
   ensure =&gt; "latest",
   on_change =&gt; sub {
     say "package was updated.";
     service someservice =&gt; "restart";
   };
 pkg "somepkg",
   ensure =&gt; "absent";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>pkg($package [, %options])</h3>
<p>Since: 0.45</p>
<p>Use this resource to install or update a package. This resource will generate reports.</p>

<pre> pkg &quot;httpd&quot;,
   ensure    =&gt; &quot;latest&quot;,    # ensure that the newest version is installed (auto-update)
   on_change =&gt; sub { say &quot;package was installed/updated&quot;; };
 pkg &quot;httpd&quot;,
   ensure =&gt; &quot;absent&quot;;    # remove the package
 pkg &quot;httpd&quot;,
   ensure =&gt; &quot;present&quot;;   # ensure that some version is installed (no auto-update)
 pkg &quot;httpd&quot;,
   ensure =&gt; &quot;2.4.6&quot;;    # ensure that version 2.4.6 is installed
 pkg &quot;apache-server&quot;,    # with a custom resource name
   package =&gt; &quot;httpd&quot;,
   ensure  =&gt; &quot;present&quot;;
</pre> <h3>install($type, $data, $options)</h3>
<p>The install function can install packages (for CentOS, OpenSuSE and Debian) and files.</p>
<p>If you need reports, please use the <b>pkg()</b> resource.</p>
<dl> 
<dt>installing a package (This is only supported on CentOS, OpenSuSE and Debian systems.)</dt> 
<dd> <pre> task &quot;prepare&quot;, &quot;server01&quot;, sub {
   install package =&gt; &quot;perl&quot;;
   # or if you have to install more packages.
   install package =&gt; [
                  &quot;perl&quot;,
                  &quot;ntp&quot;,
                  &quot;dbus&quot;,
                  &quot;hal&quot;,
                  &quot;sudo&quot;,
                  &quot;vim&quot;,
                ];
 };
    </pre> </dd> 
<dt>installing a file</dt> 
<dd>This is deprecated since 0.9. Please use File <i>file</i> instead.  <pre> task &quot;prepare&quot;, &quot;server01&quot;, sub {
   install file =&gt; &quot;/etc/passwd&quot;, {
                source =&gt; &quot;/export/files/etc/passwd&quot;,
                owner  =&gt; &quot;root&quot;,
                group  =&gt; &quot;root&quot;,
                mode  =&gt; 644,
              };
 };
    </pre> </dd> 
<dt>installing a file and do something if the file was changed.</dt> 
<dd> <pre> task &quot;prepare&quot;, &quot;server01&quot;, sub {
   install file =&gt; &quot;/etc/httpd/apache2.conf&quot;, {
                source   =&gt; &quot;/export/files/etc/httpd/apache2.conf&quot;,
                owner    =&gt; &quot;root&quot;,
                group    =&gt; &quot;root&quot;,
                mode    =&gt; 644,
                on_change =&gt; sub { say &quot;File was modified!&quot;; }
              };
 };
    </pre> </dd> 
<dt>installing a file from a template.</dt> 
<dd> <pre> task &quot;prepare&quot;, &quot;server01&quot;, sub {
   install file =&gt; &quot;/etc/httpd/apache2.tpl&quot;, {
                source   =&gt; &quot;/export/files/etc/httpd/apache2.conf&quot;,
                owner    =&gt; &quot;root&quot;,
                group    =&gt; &quot;root&quot;,
                mode    =&gt; 644,
                on_change =&gt; sub { say &quot;File was modified!&quot;; },
                template  =&gt; {
                           greeting =&gt; &quot;hello&quot;,
                           name    =&gt; &quot;Ben&quot;,
                         },
              };
 };
    </pre> </dd>
</dl>
<p>This function supports the following hooks:</p>
<dl> 
<dt>before</dt> 
<dd>This gets executed before anything is done. All original parameters are passed to it. <p>The return value of this hook overwrites the original parameters of the function-call.</p> </dd> 
<dt>before_change</dt> 
<dd>This gets executed right before the new package is installed. All original parameters are passed to it. <p>This hook is only available for package installations. If you need file hooks, you have to use the <b>file()</b> function.</p> </dd> 
<dt>after_change</dt> 
<dd>This gets executed right after the new package was installed. All original parameters, and the fact of change (&quot;{ changed =&quot; TRUE|FALSE }&gt;) are passed to it. <p>This hook is only available for package installations. If you need file hooks, you have to use the <b>file()</b> function.</p> </dd> 
<dt>after</dt> 
<dd>This gets executed right before the install() function returns. All original parameters, and any returned results are passed to it.</dd>
</dl> <h3>remove($type, $package, $options)</h3>
<p>This function will remove the given package from a system.</p>

<pre> task &quot;cleanup&quot;, &quot;server01&quot;, sub {
   remove package =&gt; &quot;vim&quot;;
 };
</pre> <h3>update_system</h3>
<p>This function does a complete system update.</p>
<p>For example <i>apt-get upgrade</i> or <i>yum update</i>.</p>

<pre> task &quot;update-system&quot;, &quot;server1&quot;, sub {
   update_system;
 };
</pre>
<p>If you want to get the packages that where updated, you can use the <i>on_change</i> hook.</p>

<pre> task &quot;update-system&quot;, &quot;server1&quot;, sub {
   update_system
     on_change =&gt; sub {
       my (@modified_packages) = @_;
       for my $pkg (@modified_packages) {
         say &quot;Name: $pkg-&gt;{name}&quot;;
         say &quot;Version: $pkg-&gt;{version}&quot;;
         say &quot;Action: $pkg-&gt;{action}&quot;;   # some of updated, installed or removed
       }
     };
 };
</pre>
<p>Options for <i>update_system</i></p>
<dl> 
<dt>update_metadata</dt> 
<dd>Set to <i>TRUE</i> if the package metadata should be updated. Since 1.5 default to <i>FALSE</i> if possible. Before 1.5 it depends on the package manager.</dd> 
<dt>update_package</dt> 
<dd>Set to <i>TRUE</i> if you want to update the packages. Default is <i>TRUE</i>.</dd> 
<dt>dist_upgrade</dt> 
<dd>Set to <i>TRUE</i> if you want to run a dist-upgrade if your distribution supports it. Default is <i>FALSE</i>.</dd>
</dl> <h3>installed_packages</h3>
<p>This function returns all installed packages and their version.</p>

<pre> task &quot;get-installed&quot;, &quot;server1&quot;, sub {
    for my $pkg (installed_packages()) {
      say &quot;name    : &quot; . $pkg-&gt;{&quot;name&quot;};
      say &quot;  version: &quot; . $pkg-&gt;{&quot;version&quot;};
    }
 };
</pre> <h3>is_installed</h3>
<p>This function tests if $package is installed. Returns 1 if true. 0 if false.</p>

<pre> task &quot;isinstalled&quot;, &quot;server01&quot;, sub {
   if( is_installed(&quot;rex&quot;) ) {
     say &quot;Rex is installed&quot;;
   }
   else {
     say &quot;Rex is not installed&quot;;
   }
 };
</pre> <h3>update_package_db</h3>
<p>This function updates the local package database. For example, on CentOS it will execute <i>yum makecache</i>.</p>

<pre> task &quot;update-pkg-db&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   update_package_db;
   install package =&gt; &quot;apache2&quot;;
 };
</pre> <h3>repository($action, %data)</h3>
<p>Add or remove a repository from the package manager.</p>
<p>For Debian: If you have no source repository, or if you don't want to add it, just remove the <i>source</i> parameter.</p>

<pre> task &quot;add-repo&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   repository &quot;add&quot; =&gt; &quot;repository-name&quot;,
      url      =&gt; &quot;http://rex.linux-files.org/debian/squeeze&quot;,
      key_url  =&gt; &quot;http://rex.linux-files.org/DPKG-GPG-KEY-REXIFY-REPO&quot;
      distro    =&gt; &quot;squeeze&quot;,
      repository =&gt; &quot;rex&quot;,
      source    =&gt; 1;
 };
</pre>
<p>To specify a key from a file use key_file =&gt; '/tmp/mykeyfile'.</p>
<p>To use a keyserver use key_server and key_id.</p>
<p>For ALT Linux: If repository is unsigned, just remove the <i>sign_key</i> parameter.</p>

<pre> task &quot;add-repo&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   repository &quot;add&quot; =&gt; &quot;altlinux-sisyphus&quot;,
      url      =&gt; &quot;ftp://ftp.altlinux.org/pub/distributions/ALTLinux/Sisyphus&quot;,
      sign_key  =&gt; &quot;alt&quot;,
      arch     =&gt; &quot;noarch, x86_64&quot;,
      repository =&gt; &quot;classic&quot;;
 };
</pre>
<p>For CentOS, Mageia and SuSE only the name and the url are needed.</p>

<pre> task &quot;add-repo&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
   repository add =&gt; &quot;repository-name&quot;,
      url =&gt; 'http://rex.linux-files.org/CentOS/$releasever/rex/$basearch/';
 };
</pre>
<p>To remove a repository just delete it with its name.</p>

<pre> task &quot;rm-repo&quot;, &quot;server1&quot;, sub {
   repository remove =&gt; &quot;repository-name&quot;;
 };
</pre>
<p>You can also use one call to repository to add repositories on multiple platforms:</p>

<pre> task &quot;add-repo&quot;, &quot;server1&quot;, &quot;server2&quot;, sub {
  repository add =&gt; myrepo =&gt; {
    Ubuntu =&gt; {
      url =&gt; &quot;http://foo.bar/repo&quot;,
      distro =&gt; &quot;precise&quot;,
      repository =&gt; &quot;foo&quot;,
    },
    Debian =&gt; {
      url =&gt; &quot;http://foo.bar/repo&quot;,
      distro =&gt; &quot;squeeze&quot;,
      repository =&gt; &quot;foo&quot;,
    },
    CentOS =&gt; {
      url =&gt; &quot;http://foo.bar/repo&quot;,
    },
  };
 };
</pre> <h3>package_provider_for $os =&gt; $type;</h3>
<p>To set another package provider as the default, use this function.</p>

<pre> user &quot;root&quot;;
 group &quot;db&quot; =&gt; &quot;db[01..10]&quot;;
 package_provider_for SunOS =&gt; &quot;blastwave&quot;;
 task &quot;prepare&quot;, group =&gt; &quot;db&quot;, sub {
    install package =&gt; &quot;vim&quot;;
 };
</pre>
<p>This example will install <i>vim</i> on every db server. If the server is a Solaris (SunOS) it will use the <i>blastwave</i> Repositories.</p>
