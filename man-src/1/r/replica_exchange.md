---
title: "replica_exchange(1)"
name: "replica_exchange"
section: "1"
letter: "r"
url: "/docs/linux/man/1-replica_exchange/"
description: "replica_exchange – Work Queue application for running replica exchange simulations using ProtoMol"
---

<p><b>replica_exchange</b> - Work Queue application for running replica exchange simulations using ProtoMol</p>
 <h2>SYNOPSIS</h2>
<pre><code>replica_exchange [options] &lt;pdb_file&gt; &lt;psf_file&gt; &lt;par_file&gt; &lt;min_temp&gt; &lt;max_temp&gt; &lt;num_replicas&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>replica_exchange</b> is a Work Queue application for running replica exchange simulations using the ProtoMol simulation package. The application supports both barrier and non-barrier based runs.</p>
<p>The barrier based run transfers the configuration files and input data for each replica to the connected <b>work_queue_worker()</b> instances, runs the ProtoMol simulation package, and gathers the output, at each Monte Carlo step. It waits for the completion of simulation of all replicas at each step before proceeding to the next step and, therefore, incorporates a barrier at each step. At the end of every step, it randomly picks two neigboring replicas, applies the metropolis criterion, and if it is satisfied, swaps the parameters of the two replicas and continues simulations.</p>
<p>The non-barrier based run is equivalent to the barrier run in the output and results produced. However, it avoids the use of a barrier by running multiple monte carlo steps for each replica until that replica is picked to attempt an exchange. By default, the application will run using this non-barrier implementation.</p>
<p>The <b>pdb_file</b>, <b>psf_file</b>, and <b>par_file</b> arguments specify the input files required for the simulation run. The <b>min_temp</b> and <b>max_temp</b> specify the temperature range in which the replicas are simulated. The number of replicas simulated is given by <b>num_replicas</b>.</p>
<p><b>replica_exchange</b> can be run on any machine accesible to work_queue_worker instances.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -n <i>&lt;name&gt;</i></b></dt> 
<dd>Specify a project name for using exclusive work_queue_worker instances.</dd> 
<dt><b> -x <i>&lt;filename&gt;</i></b></dt> 
<dd>Specify the name of the xyz file for output.</dd> 
<dt><b> -d <i>&lt;filename&gt;</i></b></dt> 
<dd>Specify the name of the dcd file for output.</dd> 
<dt><b> -m <i>&lt;number&gt;</i></b></dt> 
<dd>Specify the number of monte carlo steps. Default = 100.</dd> 
<dt><b> -s <i>&lt;number&gt;</i></b></dt> 
<dd>Specify the number of molecular dynamics steps. Default = 10000.</dd> 
<dt><b> -p <i>&lt;path&gt;</i></b></dt> 
<dd>Specify path for storing output files.</dd> 
<dt><b> -q</b></dt> 
<dd>Assign closer temperature values to replicas in the first and last quartile.</dd> 
<dt><b> -i</b></dt> 
<dd>Assume ProtoMol is installed and available in PATH on worker site.</dd> 
<dt><b> -b</b></dt> 
<dd>Use barrier in waiting for all replicas to finish their steps before attempting exchange.</dd> 
<dt><b> -l</b></dt> 
<dd>Print debuggging information.</dd> 
<dt><b> -h</b></dt> 
<dd>Show this help message.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>If the cctools are installed in a non-system directory, such as your home directory, then you must set the PYTHONPATH environment so that the workqueue python module can be found. For example:</p>

<dl> 
 
<dd> <pre>% setenv PYTHONPATH $HOME/cctools/lib/python2.4/site-packages</pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>To run a replica exchange experiment with 84 replicas in the temperature range 278 to 400K using the sample input files:</p>
<dl> 
 
<dd> <pre>% replica_exchange ww_exteq_nowater1.pdb ww_exteq_nowater1.psf par_all27_prot_lipid.inp 278 400 84</pre> </dd>
</dl>
<p>To run a replica exchange experiment, with project name ReplExch, over 250 Monte Carlo steps running 1000 molecular dynamics steps and involving 84 replicas in the temperature range 278 to 400K using the sample input files:</p>
<dl> 
 
<dd> <pre>% replica_exchange -N ReplExch -m 250 -s 1000 ww_exteq_nowater1.pdb ww_exteq_nowater1.psf par_all27_prot_lipid.inp 278 400 84</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Work Queue User Manual</b></li> <li><b>work_queue_worker(1)</b> <b>work_queue_status(1)</b> <b>work_queue_factory(1)</b> <b>condor_submit_workers(1)</b> <b>uge_submit_workers(1)</b> <b>torque_submit_workers(1)</b>    </li>
</ul>
