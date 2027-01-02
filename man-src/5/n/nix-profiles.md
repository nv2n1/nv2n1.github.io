---
title: "nix-profiles(5)"
name: "nix-profiles"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nix-profiles/"
description: "nix-profiles – Each of these symlinks is a root for the Nix garbage collector."
---

<h3>Profiles</h3>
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
