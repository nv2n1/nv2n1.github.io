---
title: "Bio::PrimerDesigner::epcr(3)"
name: "bio-primerdesigner-epcr"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-primerdesigner-epcr/"
description: "Bio::PrimerDesigner::epcr – A class for accessing the epcr binary"
---

<p>Bio::PrimerDesigner::epcr – A class for accessing the epcr binary</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::PrimerDesigner::epcr;</code></pre><h2>DESCRIPTION</h2>
<p>A low-level interface to the e-PCR binary. Uses supplied PCR primers, DNA sequence and stringency parameters to predict both expected and unexpected PCR products.</p> <h2>METHODS</h2> <h3>run</h3>
<p>Sets up the e-PCR request for a single primer combination and returns an Bio::PrimerDesigner::Result object</p>
<p>If the permute flag is true, all three possible primer combinations will be tested (ie: forward + reverse, forward + forward, reverse + reverse)</p> <h3>request</h3>
<p>Assembles the e-PCR config file and command-line arguments and send the e-PCR request to the local e-PCR binary or remote server.</p> <h3>verify</h3>
<p>Check to make that the e-PCR binary is installed and functioning properly. Since e-PCR returns nothing if no PCR product is found in the sequence, we have to be able to distinguish between a valid, undefined output from a functioning e-PCR and an undefined output for some other reason. verify uses sham e-PCR data that is known to produce a PCR product.</p> <h3>binary_name</h3>
<p>Defines the binary's name on the system.</p> <h3>list_aliases</h3>
<p>There are no aliases to list for epcr.</p> <h3>list_params</h3>
<p>Returns a list of e-PCR configuration options. Required e-PCR input is a sequence string or file and the left and right primers. Default values will be used for the remaining options if none are supplied.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2009 Sheldon McKay &lt;mckays@cshl.edu&gt;, Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 3 or any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>SEE ALSO</h2>
<p>Bio::PrimerDesigner::primer3.</p>
