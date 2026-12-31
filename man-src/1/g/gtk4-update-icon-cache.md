---

title: "gtk4-update-icon-cache(1)"
name: "gtk4-update-icon-cache"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk4-update-icon-cache/"
description: "gtk4-update-icon-cache – Icon theme caching utility"
---

<p>gtk4-update-icon-cache - Icon theme caching utility</p> <h2>SYNOPSIS</h2>
<pre><code>gtk4-update-icon-cache [OPTIONS...] &lt;PATH&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk4-update-icon-cache</b> creates <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b>-able cache files for icon themes.</p>
<p>It expects to be given the <b>PATH</b> to an icon theme directory containing an <b>index.theme</b>, e.g. <b>/usr/share/icons/hicolor</b>, and writes a <b>icon-theme.cache</b> containing cached information about the icons in the directory tree below the given directory.</p>
<p>GTK can use the cache files created by <b>gtk4-update-icon-cache</b> to avoid a lot of system call and disk seek overhead when the application starts. Since the format of the cache files allows them to be shared across multiple processes, for instance using the POSIX <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b> system call, the overall memory consumption is reduced as well.</p> <h2>OPTIONS</h2>
<p><b>-f, --force</b></p> <p>Overwrite an existing cache file even if it appears to be up-to-date.</p><p><b>-t, --ignore-theme-index</b></p> <p>Don't check for the existence of <b>index.theme</b> in the icon theme directory. Without this option, <b>gtk4-update-icon-cache</b> refuses to create an icon cache in a directory which does not appear to be the toplevel directory of an icon theme.</p><p><b>-i, --index-only</b></p> <p>Don't include image data in the cache.</p><p><b>--include-image-data</b></p> <p>Include image data in the cache.</p><p><b>-c, --source &lt;NAME&gt;</b></p> <p>Output a C header file declaring a constant <b>NAME</b> with the contents of the icon cache.</p><p><b>-q, --quiet</b></p> <p>Turn off verbose output.</p><p><b>-v, --validate</b></p> <p>Validate existing icon cache.</p>
