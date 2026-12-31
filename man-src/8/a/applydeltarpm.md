---
title: "applydeltarpm(8)"
name: "applydeltarpm"
section: "8"
letter: "a"
url: "/docs/linux/man/8-applydeltarpm/"
description: "applydeltarpm – reconstruct an rpm from a deltarpm"
---

<p>applydeltarpm – reconstruct an rpm from a deltarpm</p>
 <h2>SYNOPSIS</h2>
<pre><code>applydeltarpm [-v] [-p] [-r oldrpm] deltarpm newrpm
applydeltarpm -c|-C deltarpm
applydeltarpm [-c|-C] -s sequence
applydeltarpm -i deltarpm</code></pre><h2>DESCRIPTION</h2>
<p>applydeltarpm applies a binary delta to either an old rpm or to on-disk data to re-create a new rpm. The old rpm can be specified with the <b>-r</b> option, if no rpm name is provided on-disk data is used. You can use <b>-p</b> to make applydeltarpm print the percentage of completion, or <b>-v</b> to make it more verbose about its operation.</p>
<p>The second and third form can be used to check if the reconstruction is possible. It may fail if the on-disk data was changed (deltarpms are created in a way that config file changes do not matter) or the deltarpm does not match the rpm the delta was generated with. The <b>-c</b> option selects full (i.e. slow) on-disk checking, whereas <b>-C</b> only checks if the filesizes have not changed.</p>
<p>Instead of a full deltarpm a sequence id can be given with the <b>-s</b> <i>sequence</i> option. Such an id contains all the information that is needed to do reconstruction checking.</p>
<p>Finally information about a deltarpm can be printed with the <b>-i</b> option.</p>
 <h2>MEMORY CONSIDERATIONS</h2>
<p>applydeltarpm was written to work on systems with limited memory. It uses a paging algorithm to keep the size of in-core data low and not bring the system in an out-of-memory situation.</p>
 <h2>EXIT STATUS</h2>
<p>applydeltarpm returns 0 if the rpm could be recreated or the checking succeeded, it returns 1 and prints an error message to stderr if something failed.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-makedeltarpm/">makedeltarpm</a></b>(8), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
