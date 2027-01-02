---
title: "libmawk_initialize_stage(3)"
name: "libmawk_initialize_stage"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_initialize_stage/"
description: "libmawk_initialize_stage* – create a new libmawk context in 3 stages"
---

<p>libmawk_initialize_stage* – create a new libmawk context in 3 stages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
mawk_state_t *libmawk_initialize_stage1(void);
mawk_state_t *libmawk_initialize_stage2(mawk_state_t * m,int s ,char*"argv[]);
mawk_state_t *libmawk_initialize_stage3(mawk_state_t * m);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_initialize_stage*</b>() functions together do the same as libmawk_initialize() but allows the application to take actions between different stages. <b>libmawk_initialize_stage1</b>() returns a pointer to a newly created libmawk context. Any amount of libmawk contexts can live in parallel in an application.</p>
<p><b>libmawk_initialize_stage2</b>() can be called after a succesful stage1 call. <br/> Stage2 is responsible for processing the command line arguments and loading any script.</p>
<p>Arguments are the same as for a command line mawk session. Scripts are loaded (either from command line or from files using -f), variables are set (with -v), special options are set (with -W), etc. Unlike with libmawk_initialize(), the application may decide not to provide any script at this stage. All command line arguments are processed.</p>
<p>The most common case is that the application calls stage1 with no script, then already having a context makes some manipulations on it (for example registers some C functions that would be already called in the BEGIN part of the script that will be later loaded). Optionally before calling stage2 the application loads the actual script(s) using mawk_append_input_file().</p>
<p><b>libmawk_initialize_stage3</b>() is called as a final step of the three-stage initialization process. Stage3 is responsible for running all the BEGIN parts of all scripts loaded at stage1 or stage2. It is useful to have stage3 in a separate call to allow applications to manipulate the context right before initializing the scripts.</p>
<p>Stage2 gets the pointer returned by stage1 and stage3 gets the pointer returned by stage2. Subsequent calls to libmawk functions should get the pointer returned by stage3.</p>
 <h2>RETURN VALUE</h2>
<p>At stage 1 a pointer to a new libmawk context or NULL on error. Subsequent stages will return the same pointer or NULL on error.</p> <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_uninitialize</b>(3libmawk), <b>mawk_append_input_file(3libmawk).</b></p>
