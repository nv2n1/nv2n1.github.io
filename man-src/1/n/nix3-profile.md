---
title: "nix3-profile(1)"
name: "nix3-profile"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nix3-profile/"
description: "nix profile – manage Nix profiles"
---

<p><b>Warning</b> <br/> This program is <b></b><b>experimental</b> and its interface is subject to change.</p> <h2>Name</h2>
<p>nix profile - manage Nix profiles</p> <h2>Synopsis</h2>
<p>nix profile [option…] subcommand</p><p>where subcommand is one of the following:</p><ul> <li><b></b>nix profile add - add a package to a profile  </li> <li><b></b>nix profile diff-closures - show the closure difference between each version of a profile  </li> <li><b></b>nix profile history - show all versions of a profile  </li> <li><b></b>nix profile list - list packages in the profile  </li> <li><b></b>nix profile remove - remove packages from a profile  </li> <li><b></b>nix profile rollback - roll back to the previous version or a specified version of a profile  </li> <li><b></b>nix profile upgrade - upgrade packages using their most recent flake  </li> <li><b></b>nix profile wipe-history - delete non-current versions of a profile</li>
</ul><h2>Description</h2>
<p>nix profile allows you to create and manage <i>Nix profiles</i>. A Nix profile is a set of packages that can be installed and upgraded independently from each other. Nix profiles are versioned, allowing them to be rolled back easily.</p> <h2>Files</h2> <h3>Profiles</h3>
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
<p>The PATH environment variable should include /bin subdirectory of the profile link (e.g. ~/.nix-profile/bin) for the user environment to be visible to the user. The <b>installer</b> sets this up by default, unless you enable <b></b>use-xdg-base-directories.</p> <h3>Profile compatibility</h3> <p><b>Warning</b></p>
<p>Once you have used <b></b>nix profile you can no longer use <b></b>nix-env without first deleting $XDG_STATE_HOME/nix/profiles/profile</p> <p>Once you installed a package with <b></b>nix profile, you get the following error message when using <b></b>nix-env:</p>

<pre>$ nix-env -f '&lt;nixpkgs&gt;' -iA 'hello'
error: nix-env
profile '/home/alice/.local/state/nix/profiles/profile' is incompatible with 'nix-env'; please use 'nix profile' instead
</pre>
<p>To migrate back to nix-env you can delete your current profile:</p> <p><b>Warning</b></p>
<p>This will delete packages that have been installed before, so you may want to back up this information before running the command.</p> 
<pre> $ rm -rf &quot;${XDG_STATE_HOME-$HOME/.local/state}/nix/profiles/profile&quot;
</pre> <h2>Options</h2> <h3>Logging-related options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--debug</dd>
<dd>Set the logging verbosity level to ‘debug’.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--log-format <i>format</i></dd>
<dd>Set the format of log output; one of raw, internal-json, bar or bar-with-logs.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--print-build-logs / -L</dd>
<dd>Print full build logs on standard error.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--quiet</dd>
<dd>Decrease the logging verbosity level.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--verbose / -v</dd>
<dd>Increase the logging verbosity level.</dd></dl> <h3>Miscellaneous global options</h3>
<dl> 
<dt>•</dt> 
<dd><b></b>--help</dd>
<dd>Show usage information.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--offline</dd>
<dd>Disable substituters and consider all previously downloaded files up-to-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--option <i>name</i> <i>value</i></dd>
<dd>Set the Nix configuration setting <i>name</i> to <i>value</i> (overriding nix.conf).</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--refresh</dd>
<dd>Consider all previously downloaded files out-of-date.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><b></b>--version</dd>
<dd>Show version information.</dd></dl> <p><b>Note</b></p>
<p>See <b></b>man nix.conf for overriding configuration settings with command line flags.</p>
