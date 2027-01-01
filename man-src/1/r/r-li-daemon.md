---
title: "r.li.daemon(1)"
name: "r-li-daemon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-li-daemon/"
description: "This documentation is focused on scientists and developers who wants to implement a new landscape index computation. Refer to the r.li modules overview and g.gui.rlisetup module for user-focused documentation."
---

<p>This documentation is focused on scientists and developers who wants to implement a new landscape index computation. Refer to the r.li modules overview and g.gui.rlisetup module for user-focused documentation.</p>
<p><i>r.li.daemon</i> provides support for landscape index calculations on raster maps. It hides the management of areas, defined using g.gui.rlisetup command. It is not used like a standalone program, but its functions are a library used by all <i>r.li.[index]</i> commands. <br/> This description is a tutorial for new index definition. <br/> The developer has only to focus on a unique area, like in mathematical definitions, and has to write a C implementation of it. <br/> The areas are defined using a <i>struct</i> called <b>area_des</b> and it members are explained in the source code (doxygen) documentation.</p>
<p>To write a new index only two steps are needed:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Define a function and insert its declaration on file <b>index.h</b> in <i>r.li.daemon</i> folder, which contains all index declarations. This function must be of this kind: <br/> <pre>        int index(int fd, char ** par, area_des ad, double * result)
    </pre> where:</dd>
</dl> <ul> <li><i>fd</i> is the raster map descriptor</li> <li><i>par</i> is a matrix for special parameter (like argv in main)</li> <li><i>ad</i> is the area descriptor</li> <li><i>result</i> is where to put the index calculation result</li>
</ul><p>This function has to return 1 on success and 0 otherwise. This function type is defined using typedef named rli_func.</p><dl> 
<dt><b>2</b></dt> 
<dd>Create a main for command line arguments parsing, and call the function <br/> <pre>        int calculateIndex(char *file, rli_func *f,
                           char **parameters, char *raster, char *output);
    </pre> from the <i>r.li</i> library, for starting raster analysis. <br/> It follows the meaning of parameters:</dd>
</dl> <ul> <li><i>file</i> name of configuration file created using g.gui.rlisetup</li> <li><i>f</i> pointer to index function defined above</li> <li><i>parameters</i> pointer to index special parameters</li> <li><i>raster</i> name of raster to use</li> <li><i>output</i> output file name</li>
</ul> <p>Compile it using a changed Makefile based on the file for <i>r.li.patchdensity</i>.</p>
<p>Refer to the <i>r.li</i> library documentation in the source code and implementation of <i>r.li</i> modules for details and examples.</p> <h2>NOTES</h2>
<p>Using GRASS library function to access raster rows can slow down moving windows execution. It is recommended to use <br/>
</p>
<pre>RLI_get_cell_row(int, int, area_des)
RLI_get_fcell_row(int, int, area_des)
RLI_get_dcell_row(int, int, area_des)
</pre><p>to use an ad hoc build memory management developed to speed up the system. The documentation is in doxygen files.</p> <h2>SEE ALSO</h2>
<p><i>old r.le manual</i> <br/> <i>r.li</i> - package overview <br/> <i>g.gui.rlisetup</i></p> <h2>REFERENCES</h2>
<p>McGarigal, K., and B. J. Marks. 1995. FRAGSTATS: spatial pattern analysis program for quantifying landscape structure. USDA For. Serv. Gen. Tech. Rep. PNW-351. (PDF)</p> <h2>AUTHORS</h2>
<p>Claudio Porta and Lucio Davide Spano, students of Computer Science University of Pisa (Italy). <br/> Commission from Faunalia Pontedera (PI) <br/> Rewritten from &quot;r.le.setup&quot; by William L. Baker <br/> Various bug fixes by Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: Support for landscape index calculations on raster source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:54:21 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
