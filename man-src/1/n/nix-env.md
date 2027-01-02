---
title: "nix-env(1)"
name: "nix-env"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix-env/"
description: "nix-env – manipulate or query Nix user environments"
---

<p>nix-env - manipulate or query Nix user environments</p> <h2>Synopsis</h2>
<pre><code>nix-env operation [options] [arguments…] [--option name value] [--arg name value] [--argstr name value] [{--file | -f} path] [{--profile | -p} path] [--system-filter system] [--dry-run]</code></pre><h2>Description</h2>
<p>The command nix-env is used to manipulate Nix user environments. User environments are sets of software packages available to a user at some point in time. In other words, they are a synthesised view of the programs available in the Nix store. There may be many user environments: different users can have different environments, and individual users can switch between different environments.</p>
<p>nix-env takes exactly one <i>operation</i> flag which indicates the subcommand to be performed. The following operations are available:</p>
<ul> <li><b></b>--install  </li> <li><b></b>--upgrade  </li> <li><b></b>--uninstall  </li> <li><b></b>--set  </li> <li><b></b>--set-flag  </li> <li><b></b>--query  </li> <li><b></b>--switch-profile  </li> <li><b></b>--list-generations  </li> <li><b></b>--delete-generations  </li> <li><b></b>--switch-generation  </li> <li><b></b>--rollback</li>
</ul>
<p>These pages can be viewed offline:</p>
<dl> 
<dt>•</dt> 
<dd>man nix-env-&lt;operation&gt;.</dd>
<dd>Example: man nix-env-install</dd></dl>
<dl> 
<dt>•</dt> 
<dd>nix-env --help --&lt;operation&gt;</dd>
<dd>Example: nix-env --help --install</dd></dl> <h2>Package sources</h2>
<p>nix-env can obtain packages from multiple sources:</p>
<dl> 
<dt>•</dt> 
<dd>An attribute set of derivations from:  </dd>
</dl> <ul> <li>The <b>default Nix expression</b> (by default)  </li> <li>A Nix file, specified via --file  </li> <li>A <b>profile</b>, specified via --from-profile  </li> <li>A Nix expression that is a function which takes default expression as argument, specified via --from-expression</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>A <b>store path</b></dd>
</dl> <h2>Selectors</h2>
<p>Several operations, such as <b></b>nix-env --query and <b></b>nix-env --install, take a list of <i>arguments</i> that specify the packages on which to operate.</p>
<p>Packages are identified based on a name part and a version part of a <b>symbolic derivation name</b>:</p>
<ul> <li>name: Everything up to but not including the first dash (-) that is <i>not</i> followed by a letter.  </li> <li>version: The rest, excluding the separating dash.</li>
</ul> <p><b>Example</b></p>
<p>nix-env parses the symbolic derivation name apache-httpd-2.0.48 as:</p>

<pre>{
  &quot;name&quot;: &quot;apache-httpd&quot;,
  &quot;version&quot;: &quot;2.0.48&quot;
}
</pre>
<p><b>Example</b></p>
<p>nix-env parses the symbolic derivation name firefox.* as:</p>

<pre>{
  &quot;name&quot;: &quot;firefox.*&quot;,
  &quot;version&quot;: &quot;&quot;
}
</pre> <p>The name parts of the <i>arguments</i> to nix-env are treated as extended regular expressions and matched against the name parts of derivation names in the package source. The match is case-sensitive. The regular expression can optionally be followed by a dash (-) and a version number; if omitted, any version of the package will match. For details on regular expressions, see <b></b><b><a href="/docs/linux/man/7-regex/">regex</a></b>(7).</p> <p><b>Example</b></p>
<p>Common patterns for finding package names with nix-env:</p>
<dl> 
<dt>•</dt> 
<dd>firefox</dd>
<dd>Matches the package name firefox and any version.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>firefox-32.0</dd>
<dd>Matches the package name firefox and version 32.0.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>gtk\\+</dd>
<dd>Matches the package name gtk+. The + character must be escaped using a backslash (\) to prevent it from being interpreted as a quantifier, and the backslash must be escaped in turn with another backslash to ensure that the shell passes it on.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>.\*</dd>
<dd>Matches any package name. This is the default for most commands.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>'.*zip.*'</dd>
<dd>Matches any package name containing the string zip. Note the dots: '*zip*' does not work, because in a regular expression, the character * is interpreted as a quantifier.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>'.*(firefox|chromium).*'</dd>
<dd>Matches any package name containing the strings firefox or chromium.</dd></dl> <h2>Files</h2>
<p>nix-env operates on the following files.</p> <h3>Default Nix expression</h3>
<p>The source for the <b>Nix expressions</b> used by <b></b>nix-env by default:</p>
<ul> <li>~/.nix-defexpr  </li> <li>$XDG_STATE_HOME/nix/defexpr if <b></b>use-xdg-base-directories is set to true.</li>
</ul>
<p>It is loaded as follows:</p>
<ul> <li>If the default expression is a file, it is loaded as a Nix expression.  </li> <li>If the default expression is a directory containing a default.nix file, that default.nix file is loaded as a Nix expression.  </li> <li>If the default expression is a directory without a default.nix file, then its contents (both files and subdirectories) are loaded as Nix expressions. The expressions are combined into a single attribute set, each expression under an attribute with the same name as the original file or subdirectory. Subdirectories without a default.nix file are traversed recursively in search of more Nix expressions, but the names of these intermediate directories are not added to the attribute paths of the default Nix expression.</li>
</ul>
<p>Then, the resulting expression is interpreted like this:</p>
<ul> <li>If the expression is an attribute set, it is used as the default Nix expression.  </li> <li>If the expression is a function, an empty set is passed as argument and the return value is used as the default Nix expression.</li>
</ul> <p><b>Example</b></p>
<p>If the default expression contains two files, foo.nix and bar.nix, then the default Nix expression will be equivalent to</p>

<pre>{
  foo = import ~/.nix-defexpr/foo.nix;
  bar = import ~/.nix-defexpr/bar.nix;
}
</pre> <p>The file <b></b>manifest.nix is always ignored.</p>
<p>The command <b></b>nix-channel places a symlink to the current user’s <b>channels</b> in this directory, the <b>user channel link</b>. This makes all subscribed channels available as attributes in the default expression.</p> <h3>User channel link</h3>
<p>A symlink that ensures that <b></b>nix-env can find the current user’s <b>channels</b>:</p>
<ul> <li>~/.nix-defexpr/channels  </li> <li>$XDG_STATE_HOME/nix/defexpr/channels if <b></b>use-xdg-base-directories is set to true.</li>
</ul>
<p>This symlink points to:</p>
<ul> <li>$XDG_STATE_HOME/nix/profiles/channels for regular users  </li> <li>$NIX_STATE_DIR/profiles/per-user/root/channels for root</li>
</ul>
<p>In a multi-user installation, you may also have ~/.nix-defexpr/channels_root, which links to the channels of the root user.</p> <h3>Profiles</h3>
<p>A directory that contains links to profiles managed by <b></b>nix-env and <b></b>nix profile:</p>
<ul> <li>$XDG_STATE_HOME/nix/profiles for regular users  </li> <li>$NIX_STATE_DIR/profiles/per-user/root if the user is root</li>
</ul>
<p>A profile is a directory of symlinks to files in the Nix store.</p> <h3>Filesystem layout</h3>
<p>Profiles are versioned as follows. When using a profile named <i>path</i>, <i>path</i> is a symlink to <i>path</i>-<i>N</i>-link, where <i>N</i> is the version of the profile. In turn, <i>path</i>-<i>N</i>-link is a symlink to a path in the Nix store. For example:</p>

<pre>$ ls -l ~alice/.local/state/nix/profiles/profile*
lrwxrwxrwx 1 alice users 14 Nov 25 14:35 /home/alice/.local/state/nix/profiles/profile -&gt; profile-7-link
lrwxrwxrwx 1 alice users 51 Oct 28 16:18 /home/alice/.local/state/nix/profiles/profile-5-link -&gt; /nix/store/q69xad13ghpf7ir87h0b2gd28lafjj1j-profile
lrwxrwxrwx 1 alice users 51 Oct 29 13:20 /home/alice/.local/state/nix/profiles/profile-6-link -&gt; /nix/store/6bvhpysd7vwz7k3b0pndn7ifi5xr32dg-profile
lrwxrwxrwx 1 alice users 51 Nov 25 14:35 /home/alice/.local/state/nix/profiles/profile-7-link -&gt; /nix/store/mp0x6xnsg0b8qhswy6riqvimai4gm677-profile
</pre>
<p>Each of these symlinks is a root for the Nix garbage collector.</p>
<p>The contents of the store path corresponding to each version of the profile is a tree of symlinks to the files of the installed packages, e.g.</p>

<pre>$ ll -R ~eelco/.local/state/nix/profiles/profile-7-link/
/home/eelco/.local/state/nix/profiles/profile-7-link/:
total 20
dr-xr-xr-x 2 root root 4096 Jan  1  1970 bin
-r--r--r-- 2 root root 1402 Jan  1  1970 manifest.nix
dr-xr-xr-x 4 root root 4096 Jan  1  1970 share
/home/eelco/.local/state/nix/profiles/profile-7-link/bin:
total 20
lrwxrwxrwx 5 root root 79 Jan  1  1970 chromium -&gt; /nix/store/cyxny9d1zjb9l9103fr6j6kavp3bqjxf-chromium-86.0.4240.111/bin/chromium
lrwxrwxrwx 7 root root 87 Jan  1  1970 spotify -&gt; /nix/store/w9182874m1bl56smps3m5zjj36jhp3rn-spotify-1.1.26.501.gbe11e53b-15/bin/spotify
lrwxrwxrwx 3 root root 79 Jan  1  1970 zoom-us -&gt; /nix/store/wbhg2ga8f3h87s9h5k0slxk0m81m4cxl-zoom-us-5.3.469451.0927/bin/zoom-us
/home/eelco/.local/state/nix/profiles/profile-7-link/share/applications:
total 12
lrwxrwxrwx 4 root root 120 Jan  1  1970 chromium-browser.desktop -&gt; /nix/store/sqzyx2l85i6j2a77pnyvglh3bvzwmjjp-chromium-unwrapped-86.0.4240.111/share/applications/chromium-browser.desktop
lrwxrwxrwx 7 root root 110 Jan  1  1970 spotify.desktop -&gt; /nix/store/w9182874m1bl56smps3m5zjj36jhp3rn-spotify-1.1.26.501.gbe11e53b-15/share/applications/spotify.desktop
lrwxrwxrwx 3 root root 107 Jan  1  1970 us.zoom.Zoom.desktop -&gt; /nix/store/wbhg2ga8f3h87s9h5k0slxk0m81m4cxl-zoom-us-5.3.469451.0927/share/applications/us.zoom.Zoom.desktop
…
</pre>
<p>Each profile version contains a manifest file: - <b></b>manifest.nix used by <b></b>nix-env. - <b></b>manifest.json used by <b></b>nix profile (experimental).</p> <h3>User profile link</h3>
<p>A symbolic link to the user’s current profile:</p>
<ul> <li>~/.nix-profile  </li> <li>$XDG_STATE_HOME/nix/profile if <b></b>use-xdg-base-directories is set to true.</li>
</ul>
<p>By default, this symlink points to:</p>
<ul> <li>$XDG_STATE_HOME/nix/profiles/profile for regular users  </li> <li>$NIX_STATE_DIR/profiles/per-user/root/profile for root</li>
</ul>
<p>The PATH environment variable should include /bin subdirectory of the profile link (e.g. ~/.nix-profile/bin) for the user environment to be visible to the user. The <b>installer</b> sets this up by default, unless you enable <b></b>use-xdg-base-directories.</p>
