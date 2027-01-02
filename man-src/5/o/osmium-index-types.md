---
title: "osmium-index-types(5)"
name: "osmium-index-types"
section: "5"
letter: "o"
url: "/docs/linux/man/5-osmium-index-types/"
description: "osmium-index-types – Index types used to store node locations"
---

<p>osmium-index-types – Index types used to store node locations</p> <h2>DESCRIPTION</h2>
<p>The <b>osmium add-locations-to-ways</b> and <b>osmium</b> <b>export</b> commands have to keep an index of the node locations in memory or in a temporary file on disk while doing their work. There are several different ways this can be done which have different advantages and disadvantages.</p>
<p>Use the <b>--show-index-types/-I</b> option on these commands to show all available index types. It depends on your operating system which index types are available.</p>
<p>Use the <b>--index-type/-i</b> option on these commands to set the index type to be used.</p>
<p>The default index type is flex_mem which will keep all data in memory and works for small extracts as well as the whole planet file. It is the right choice for almost all use cases if you have enough memory to keep the whole index in memory.</p>
<p>For the <b>osmium export</b> command, the special type none is used when reading from files with the node locations on the ways. (See <b>osmium-add-node-locations-to-ways</b>(1) for how to get a file like this.)</p>
<p>You can use one of the file-based indexes for the node location store to minimize memory use, but performance will suffer. In this case use sparse_file_array if you have a small or medium sized extract and dense_file_array if you are working with a full planet or a really large extract.</p>
<p>When using the file-based index types (*_file_array), add the filename you want to use for the index after a comma to the index types like so:</p>
<p>... -i dense_file_array,index.dat ...</p> <h2>MEMORY USE</h2>
<p>It depends on the index type used how much memory is needed:</p>
<ul> <li>For sparse_*_array types 16 bytes per node in the input file are used.</li> <li>For dense_*_array types 8 bytes times the largest node ID in the input file are used.</li>
</ul>
<p>The *_mem_* types use potentially up to twice this amount.</p>
<p>The *mem* and *mmap* types store the data in memory, the *file* types in a file on disk.</p>
<p>The flex_mem type automatically switches between something similar to sparse_mmap_array for smaller extracts and dense_mmap_array for larger extracts or the whole planet file.</p>
<p>If you specify the <b>--verbose/-v</b> option, Osmium will display how much memory was used for the index.</p> <h2>SEE ALSO</h2>
<ul> <li><b>osmium</b>(1), <b>osmium-add-locations-to-ways</b>(1), <b>osmium-export</b>(1)</li> <li><a href="https://osmcode.org/osmium-tool/">Osmium website</a></li> <li><a href="https://osmcode.org/osmium-concepts/#indexes">Index types</a></li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013-2026 Jochen Topf &lt;jochen@topf.org&gt;.</p>
<p>License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>CONTACT</h2>
<p>If you have any questions or want to report a bug, please go to https://osmcode.org/contact.html</p> <h2>AUTHORS</h2>
<p>Jochen Topf &lt;jochen@topf.org&gt;.</p>
