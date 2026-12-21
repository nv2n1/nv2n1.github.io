---

title: "xdg-user-dirs-update(1)"
name: "xdg-user-dirs-update"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdg-user-dirs-update/"
description: "xdg-user-dirs-update – Update XDG user dir configuration"
---

<p>xdg-user-dirs-update – Update XDG user dir configuration</p> <h2>SYNOPSIS</h2>
<pre><code>xdg-user-dirs-update [OPTION...]
    [--set NAME PATH...]</code></pre><h2>DESCRIPTION</h2>
<p><b>xdg-user-dirs-update</b> updates the current state of the users user-dirs.dirs. If none existed before then one is created based on the system default values, or falling back to the old non-translated filenames if such directories exists. The list of old directories used are: ~/Desktop, ~/Templates and ~/Public.</p>
<p>If an old configuration exists it is updated with any new default directories. Additionally, any configured directories that point to non-existing locations are reset by pointing then to the users home directory. This typically happens when the users removed the directory, so they likely don't want to use it anymore.</p>
<p>On the first run a user-dirs.locale file is created containing the locale that was used for the translation. This is used later by GUI tools like <b>xdg-user-dirs-gtk-update</b> to detect if the locale was changed, letting you to migrate from the old names.</p>
<p><b>xdg-user-dirs-update</b> is normally run automatically at the start of a user session to update the XDG user dirs according to the users locale.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--help</b></p>
<p>Print help output and exit.</p>
<p><b>--force</b></p>
<p>Update existing user-dirs.dirs, but force a full reset. This means: Don't reset nonexisting directories to HOME, rather recreate the directory. Never use backwards compatible non-translated names. Always recreate user-dirs.locale.</p>
<p><b>--dummy-output </b><b></b><i>PATH</i></p>
<p>Write the configuration to <i>PATH</i> instead of the default configuration file. Also, no directories are created.</p>
<p><b>--set </b><b></b><i>NAME</i><b> </b><b></b><i>PATH</i></p>
<p>Sets the XDG user dir with the given name.</p><p><i>NAME</i> should be one of the following:</p>
<p>DESKTOP</p>
<p>DOWNLOAD</p>
<p>TEMPLATES</p>
<p>PUBLICSHARE</p>
<p>DOCUMENTS</p>
<p>MUSIC</p>
<p>PICTURES</p>
<p>VIDEOS</p>
<p><i>PATH</i> must be an absolute path, e.g. $HOME/Some/Directory.</p> <h2>FILES</h2>
<p>The XDG user dirs configuration is stored in the user-dirs.dirs file in the location pointed to by the <b>XDG_CONFIG_HOME</b> environment variable.</p> <h2>ENVIRONMENT</h2>
<p>The <b>XDG_CONFIG_HOME</b> environment variable determines where the user-dirs.dirs file is located.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xdg-user-dir/">xdg-user-dir</a></b>(1), <b>user-dirs.dirs</b>(5), <b>user-dirs.defaults</b>(5), <b>user-dirs.conf</b>(5).</p> <h2>AUTHOR</h2>
<p><b>Alexander Larsson</b> &lt;alexl@redhat.com&gt;</p>
<p>Developer</p>
