---
title: "RsbLib(3)"
name: "rsblib"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsblib/"
description: "RsbLib – Class initializing/finalizing librsb state."
---

<p>RsbLib – Class initializing/finalizing librsb state.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rsb.hpp&gt;</code></pre><h3>Public Member Functions</h3><pre><code>RSBP_RVT Err_t set_opt_str (const rsb_char_t *opnp, const rsb_char_t *opvp)
RSBP_RVT Err_t set_opt (enum rsb_opt_t iof, const void *iop)
RSBP_RVT Err_t get_opt (enum rsb_opt_t iof, void *iop) const
rsb_string_t get_opt (enum rsb_opt_t iof) const
RSBP_RVT Err_t set_num_threads (rsb_int_t nt)
rsb_int_t get_num_threads (void) const
RSBP_RVT Err_t reinit (struct rsb_initopts *iop)
RSBP_DEPRECATED RsbLib (bool verbose)
RsbLib (void)
size_t meminfo (void)
~RsbLib (void)</code></pre><h2>Detailed Description</h2>
<p>Class initializing/finalizing librsb state.</p>
<p>Before creating any RsbMatrix objects, make sure you have initialized librsb by creating one single <b>RsbLib</b><b> object. Similarly, </b>RsbMatrix<b> object shall leave scope after the </b><b>RsbLib</b><b> object has been deallocated.</b></p>

<p>Several librsb options can be queried or changed via e.g. <b>get_opt()</b>, <b>set_opt()</b>, <b>get_num_threads()</b>, <b>set_num_threads()</b>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3><b>RSBP_DEPRECATED</b> RsbLib::RsbLib (bool verbose) [inline]</h3>
<p>Initialize librsb.</p>
<p><b>See also</b></p>
<p><b>rsb_lib_reinit()</b>.</p> <h3>RsbLib::RsbLib (void ) [inline]</h3>
<p>Initialize librsb.</p>
<p><b>See also</b></p>
<p><b>rsb_lib_reinit()</b>.</p> <h3>RsbLib::~RsbLib (void ) [inline]</h3>
<p>Destructor: finalize librsb.</p>

<p>This is being invoked at the end of the scope of a <b>RsbLib</b><b> object: typically at application's end.</b></p> <h2>Member Function Documentation</h2> <h3><b>rsb_int_t</b> RsbLib::get_num_threads (void ) const [inline]</h3>
<p>Indirect interface to rsb_lib_get_opt.</p> <h3>rsb_string_t RsbLib::get_opt (enum <b>rsb_opt_t</b> iof) const [inline]</h3>
<p>Interface to rsb_lib_get_opt.</p>
<p><b>Warning</b></p>
<p>Only RSB_IO_WANT_MEMORY_HIERARCHY_INFO_STRING is supported for now.</p> <h3><b>RSBP_RVT</b> Err_t RsbLib::get_opt (enum <b>rsb_opt_t</b> iof, void * iop) const [inline]</h3>
<p>Interface to rsb_lib_get_opt.</p> <h3>size_t RsbLib::meminfo (void ) [inline]</h3>
<p>Provide memory debug info from librsb and return usage amount. Only effective if librsb configured accordingly.</p>

<p>On error, throw an exception.</p> <h3><b>RSBP_RVT</b> Err_t RsbLib::reinit (struct <b>rsb_initopts</b> * iop) [inline]</h3>
<p>Interface to <b>rsb_lib_reinit()</b>.</p> <h3><b>RSBP_RVT</b> Err_t RsbLib::set_num_threads (<b>rsb_int_t</b> nt) [inline]</h3>
<p>Indirect interface to rsb_lib_set_opt.</p> <h3><b>RSBP_RVT</b> Err_t RsbLib::set_opt (enum <b>rsb_opt_t</b> iof, const void * iop) [inline]</h3>
<p>Interface to rsb_lib_set_opt.</p> <h3><b>RSBP_RVT</b> Err_t RsbLib::set_opt_str (const <b>rsb_char_t</b> * opnp, const <b>rsb_char_t</b> * opvp) [inline]</h3>
<p>Interface to rsb_lib_set_opt_str.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for librsb from the source code.</p>
