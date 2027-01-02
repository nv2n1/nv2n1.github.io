---
title: "lamssi_coll(7)"
name: "lamssi_coll"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lamssi_coll/"
description: "lamssi_collectives – overview of LAM's MPI collective SSI modules"
---

<p>lamssi_collectives – overview of LAM's MPI collective SSI modules</p> <h2>DESCRIPTION</h2>
<p>The &quot;kind&quot; for collectives SSI modules is &quot;coll&quot;. Specifically, the string &quot;coll&quot; (without the quotes) is the prefix that should be used with the <i>mpirun</i> command line with the <i>-ssi</i> switch. For example:</p>
<dl> 
<dt>mpirun -ssi coll_base_crossover 4 C my_mpi_program</dt> 

</dl>
<p>LAM currently has three coll modules:</p>
<dl> 
<dt><i>lam_basic</i></dt> 
<dd>A full implementation of MPI collectives on intracommunicators. The algorithms are the same as were in the LAM 6.5 series. Collectives on intercommunicators are undefined, and will result in run-time errors.</dd> 
<dt><i>impi</i></dt> 
<dd>Collective functions for IMPI communicators. These are mostly un-implemented; only the basics exist: <i>MPI_BARRIER</i> and <i>MPI_REDUCE</i>.</dd> 
<dt><i>shmem</i></dt> 
<dd>Shared memory collectives.</dd> 
<dt><i>smp</i></dt> 
<dd>SMP-aware collectives (based on the MagPIe algorithms). The following algorithms provide SMP-aware performance on multiprocessors: <i>MPI_ALLREDUCE</i>, <i>MPI_ALLTOALL</i>, <i>MPI_ALLTOALLV</i>, <i>MPI_BARRIER</i>, <i>MPI_BCAST</i>, <i>MPI_GATHER</i>, <i>MPI_GATHERV</i>, <i>MPI_REDUCE</i>, <i>MPI_SCATTER</i>, and <i>MPI_SCATTERV</i>. Note that the reduction algorithms must be specifically enabled by marking the operations as associative before they will be used. All other MPI collectives will fall back to their <i>lam_basic</i> equivalents.</dd>
</dl>
<p>More collective modules are likely to be implemented in the future.</p> <h2>COLL MODULE PARAMETERS</h2>
<p>In the discussion below, the parameters are discussed in terms of <i>kind</i> and <i>value</i>. Unlike other SSI module kinds, since coll modules are selected on a per-communicator basis, the <i>kind</i> and <i>value</i> may be specified as attributes to a parent communicator.</p>
<p>Need to write much more here.</p> <h3>Selecting a coll module</h3>
<p>coll modules are selected on a per-communicator basis. They are selected when the communicator is created, and remain the active coll module for the life of that communicator. For example, different coll modules may be assigned to MPI_COMM_WORLD and MPI_COMM_SELF. In most cases LAM/MPI will select the best coll module automatically. For example, when a communicator spans multiple nodes and at least one node has multiple MPI processes, the <i>smp</i> module will automatically be selected.</p>
<p>However, the <i>LAM_MPI_SSI_COLL</i> keyval can be used to set an attribute on a communicator that is used to create a new communicator. The attribute should have the value of the string name of the coll module to use. If that module cannot be used, an MPI exception will occur. This attribute is only examined on the parent communicator when a new communicator is created.</p> <h3>coll SSI Parameters</h3>
<p>The coll modules accept several parameters:</p>
<dl> 
<dt>coll_associative</dt> 
<dd>Because of specific wording in the MPI standard, LAM/MPI can effectively not assume that any reduction operator is associative (at least, not without additional overhead). Hence, LAM/MPI relies on the user to indicate that certain operations are associative. If the user sets the <i>coll_associative</i> SSI parameter to 1, LAM/MPI may assume that the reduction operator is assocative, and may be able to optimize the overall reduction operation. If it is 0 or undefined, LAM/MPI will assume that the reduction operation is <b>not</b> associative, and will use strict linear ordering of reduction operations (regardless of data locality). This attribute is checked every time a reduction operator is invoked. The User's Guide contains more information on this topic.</dd> 
<dt>coll_crossover</dt> 
<dd>This parameter determines the maximum number of processes in a communicator that will use linear algorithms. This SSI parameter is only checked during <i>MPI_INIT</i>.</dd> 
<dt>coll_reduce_crossover</dt> 
<dd>During reduction operations, it makes sense to use the number of bytes to be transferred rather than the number of processes as a metric whether to use linear or logrithmic algorithms. This parameter indicates the maxmimum number of bytes to be transferred by each process by a linear algorithm. This SSI parameter is only checked during <i>MPI_INIT</i>.</dd>
</dl> <h3>Notes on the smp coll Module</h3>
<p>The <i>smp</i> coll module is based on the algorithms from the MagPIe project. It is not yet complete; there are still more algorithms that can be optmized for SMP-aware execution -- by the time that LAM/MPI was frozen in preparation for release, only some of the algorithms had been completed. It is expected that future versions of LAM/MPI will have more SMP-optimized algorithms.</p>
<p>The User's Guide contains much more detail about the <i>smp</i> module. In particular, the <i>coll_associative</i> SSI parameter must be 1 for the SMP-aware reduction algorithms to be used. If it is 0 or undefined, the corresponding <i>lam_basic</i> algorithms will be used. The <i>coll_associative</i> attribute is checked at every invocation of the reduction algorithms.</p> <h2>SEE ALSO</h2>
<p>lamssi(7), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), LAM User's Guide</p>
