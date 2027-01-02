---
title: "Bio::PrimerDesigner::primer3(3)"
name: "bio-primerdesigner-primer3"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-primerdesigner-primer3/"
description: "Bio::PrimerDesigner::primer3 – An class for accessing primer3"
---

<p>Bio::PrimerDesigner::primer3 – An class for accessing primer3</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::PrimerDesigner::primer3;</code></pre><h2>METHODS</h2>
<p>Methods are called using the simplifed alias for each primer3 result or the raw primer3 BoulderIO key. Use the raw_output method to view the raw output.</p> <h3>binary_name</h3>
<p>Defines the binary's name on the system.</p> <h3>check_params</h3>
<p>Make sure we have required primer3 arguments.</p> <h3>design</h3>
<p>Build the primer3 config file, run primer3, then parse the results. Expects to be passed a hash of primer3 input options. Returns an object that can be used to call result methods.</p> <h3>request</h3>
<p>Figures out where the primer3 binary resides and accesses it with a list of parameters for designing primers.</p> <h3>check_results</h3>
<p>Verify the validity of the design results.</p> <h3>list_aliases</h3>
<p>Prints a list of shorthand aliases for the primer3 BoulderIO input format. The full input/ouput options and the aliases can be used interchangeably.</p> <h3>list_params</h3>
<p>Returns a list of primer3 configuration options. primer3 will use reasonable default options for most parameters.</p> <h3>example</h3>
<p>Runs a sample remote primer design job. Returns an Bio::PrimerDesigner::Result object.</p> <h3>_example_dna</h3>
<p>Returns an example DNA sequence.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2009 Sheldon McKay &lt;mckays@cshl.edu&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 or any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>SEE ALSO</h2>
<p>Bio::PrimerDesigner::epcr.</p>
