---
title: "spank(7)"
name: "spank"
section: "7"
letter: "s"
url: "/docs/linux/man/7-spank/"
description: "SPANK – Slurm Plug-in Architecture for Node and job (K)control"
---

<p><b>SPANK</b> - Slurm Plug-in Architecture for Node and job (K)control</p>
 <h2>DESCRIPTION</h2>
<p>This manual briefly describes the capabilities of the Slurm Plug-in Architecture for Node and job Kontrol (<b>SPANK</b>) as well as the <b>SPANK</b> configuration file: (By default: <b>plugstack.conf</b>.)</p>
<p><b>SPANK</b> provides a very generic interface for stackable plug-ins which may be used to dynamically modify the job launch code in Slurm. <b>SPANK</b> plugins may be built without access to Slurm source code. They need only be compiled against Slurm's <b>spank.h</b> header file, added to the <b>SPANK</b> config file <b>plugstack.conf</b>, and they will be loaded at runtime during the next job launch. Thus, the <b>SPANK</b> infrastructure provides administrators and other developers a low cost, low effort ability to dynamically modify the runtime behavior of Slurm job launch.</p>
<p><b>NOTE</b>: All <b>SPANK</b> plugins should be recompiled when upgrading Slurm to a new major release. The <b>SPANK</b> API is not guaranteed to be ABI compatible between major releases. Any <b>SPANK</b> plugin linking to any of the Slurm libraries should be carefully checked as the Slurm APIs and headers can change between major releases.</p> <h2>SPANK PLUGINS</h2>
<p><b>SPANK</b> plugins are loaded in up to five separate contexts during a <b>Slurm</b> job. Briefly, the five contexts are:</p>

<dl> 
<dt><b>local</b></dt> 
<dd>In <b>local</b> context, the plugin is loaded by <b>srun</b>. (i.e. the &quot;local&quot; part of a parallel job).</dd>
</dl>
<dl> 
<dt><b>remote</b></dt> 
<dd>In <b>remote</b> context, the plugin is loaded by <b>slurmstepd</b>. (i.e. the &quot;remote&quot; part of a parallel job).</dd>
</dl>
<dl> 
<dt><b>allocator</b></dt> 
<dd>In <b>allocator</b> context, the plugin is loaded in one of the job allocation utilities <b>salloc</b>, <b>sbatch</b> or <b>scrontab</b>.</dd>
</dl>
<dl> 
<dt><b>slurmd</b></dt> 
<dd>In <b>slurmd</b> context, the plugin is loaded in the <b>slurmd</b> daemon itself. <b>NOTE</b>: Plugins loaded in slurmd context persist for the entire time slurmd is running, so if configuration is changed or plugins are updated, slurmd must be restarted for the changes to take effect.</dd>
</dl>
<dl> 
<dt><b>job_script</b></dt> 
<dd>In the <b>job_script</b> context, plugins are loaded in the context of the job prolog or epilog. <b>NOTE</b>: Plugins are loaded in <b>job_script</b> context on each run on the job prolog or epilog, in a separate address space from plugins in <b>slurmd</b> context. This means there is no state shared between this context and other contexts, or even between one call to <b>slurm_spank_job_prolog</b> or <b>slurm_spank_job_epilog</b> and subsequent calls.</dd>
</dl>
<p>In local context, only the <b>init</b>, <b>exit</b>, <b>init_post_opt</b>, and <b>local_user_init</b> functions are called. In allocator context, only the <b>init</b>, <b>exit</b>, and <b>init_post_opt</b> functions are called. Similarly, in slurmd context, only the <b>init</b> and <b>slurmd_exit</b> callbacks are active, and in the job_script context, only the <b>job_prolog</b> and <b>job_epilog</b> callbacks are used. Plugins may query the context in which they are running with the <b>spank_context</b> and <b>spank_remote</b> functions defined in <b>spank.h</b>.</p>
<p><b>SPANK</b> plugins may be called from multiple points during the Slurm job launch. A plugin may define the following functions:</p>

<dl> 
<dt><b>slurm_spank_init</b></dt> 
<dd>Called just after plugins are loaded. In remote context, this is just after job step is initialized. This function is called before any plugin option processing.</dd>
</dl>
<dl> 
<dt><b>slurm_spank_job_prolog</b></dt> 
<dd>Called at the same time as the job prolog. If this function returns a non-zero value and the <b>SPANK</b> plugin that contains it is required in the <b>plugstack.conf</b>, the node that this is run on will be drained.</dd>
</dl>
<dl> 
<dt><b>slurm_spank_init_post_opt</b></dt> 
<dd>Called at the same point as <b>slurm_spank_init</b>, but after all user options to the plugin have been processed. The reason that the <b>init</b> and <b>init_post_opt</b> callbacks are separated is so that plugins can process system-wide options specified in plugstack.conf in the <b>init</b> callback, then process user options, and finally take some action in <b>slurm_spank_init_post_opt</b> if necessary. In the case of a heterogeneous job, <b>slurm_spank_init</b> is invoked once per job component.</dd>
</dl>
<dl> 
<dt><b>slurm_spank_local_user_init</b></dt> 
<dd>Called in local (<b>srun</b>) context only after all options have been processed. This is called after the job ID and step IDs are available. This happens in <b>srun</b> after the allocation is made, but before tasks are launched.</dd>
</dl>
<dl> 
<dt><b>slurm_spank_user_init</b></dt> 
<dd>Called after privileges are temporarily dropped. (remote context only)</dd>
</dl>
<dl> 
<dt><b>slurm_spank_task_init_privileged</b></dt> 
<dd>Called for each task just after fork, but before all elevated privileges are dropped. This can run in parallel with <b>slurm_spank_task_post_fork</b>. (remote context only)</dd>
</dl>
<dl> 
<dt><b>slurm_spank_task_init</b></dt> 
<dd>Called for each task just before execve (2). If you are restricting memory with cgroups, memory allocated here will be in the job's cgroup. (remote context only)</dd>
</dl>
<dl> 
<dt><b>slurm_spank_task_post_fork</b></dt> 
<dd>Called for each task from parent process after fork (2) is complete. Due to the fact that <b>slurmd</b> does not exec any tasks until all tasks have completed fork (2), this call is guaranteed to run before the user task is executed. This can run in parallel with <b>slurm_spank_task_init_privileged</b>. (remote context only)</dd>
</dl>
<dl> 
<dt><b>slurm_spank_task_exit</b></dt> 
<dd>Called for each task as its exit status is collected by Slurm. (remote context only)</dd>
</dl>
<dl> 
<dt><b>slurm_spank_exit</b></dt> 
<dd>Called once just before <b>slurmstepd</b> exits in remote context. In local context, called before <b>srun</b> exits.</dd>
</dl>
<dl> 
<dt><b>slurm_spank_job_epilog</b></dt> 
<dd>Called at the same time as the job epilog. If this function returns a non-zero value and the <b>SPANK</b> plugin that contains it is required in the <b>plugstack.conf</b>, the node that this is run on will be drained.</dd>
</dl>
<dl> 
<dt><b>slurm_spank_slurmd_exit</b></dt> 
<dd>Called in slurmd when the daemon is shut down.</dd>
</dl>
<p>All of these functions have the same prototype, for example:</p>
<pre>   int <b>slurm_spank_init</b> (spank_t spank, int ac, char *argv[])</pre>

<p>Where <b>spank</b> is the <b>SPANK</b> handle which must be passed back to Slurm when the plugin calls functions like <b>spank_get_item</b> and <b>spank_getenv</b>. Configured arguments (See <b>CONFIGURATION</b> below) are passed in the argument vector <b>argv</b> with argument count <b>ac</b>.</p>
<p>A plugin may also define the following variables that will be used by Slurm:</p>

<dl> 
<dt><b>slurm_spank_init_failure_mode</b></dt> 
<dd>When a slurm_spank_init call fails, change how that failure is handled by Slurm. Recognized values are:</dd>
</dl> <dl> 
<dt><b>ESPANK_NODE_FAILURE</b></dt> 
<dd>Slurm considers the node to be at fault and marks it as drained. The job may be requeued. This is the default.</dd>
</dl>
<dl> 
<dt><b>ESPANK_JOB_FAILURE</b></dt> 
<dd>Slurm considers the job to be at fault and marks it as failed (not to be requeued). The node will not be drained.</dd>
</dl>
<p><b>SPANK</b> plugins can query the current list of supported slurm_spank symbols to determine if the current version supports a given plugin hook. This may be useful because the list of plugin symbols may grow in the future. The query is done using the <b>spank_symbol_supported</b> function, which has the following prototype:</p>
<pre>    int <b>spank_symbol_supported</b> (const char *sym);</pre>

<p>The return value is 1 if the symbol is supported, 0 if not.</p>
<p><b>SPANK</b> plugins do not have direct access to internally defined Slurm data structures. Instead, information about the currently executing job is obtained via the <b>spank_get_item</b> function call.</p>
<pre>  spank_err_t <b>spank_get_item</b> (spank_t spank, spank_item_t item, ...);</pre>
<p>The <b>spank_get_item</b> call must be passed the current <b>SPANK</b> handle as well as the item requested, which is defined by the passed <b>spank_item_t</b>. A variable number of pointer arguments are also passed, depending on which item was requested by the plugin. A list of the valid values for <b>item</b> is kept in the <b>spank.h</b> header file. Some examples are:</p>

<dl> 
<dt><b>S_JOB_UID</b></dt> 
<dd>User id for running job. (uid_t *) is third arg of <b>spank_get_item</b></dd>
</dl>
<dl> 
<dt><b>S_JOB_STEPID</b></dt> 
<dd>Job step id for running job. (uint32_t *) is third arg of <b>spank_get_item</b>.</dd>
</dl>
<dl> 
<dt><b>S_TASK_EXIT_STATUS</b></dt> 
<dd>Exit status for exited task. Only valid from <b>slurm_spank_task_exit</b>. (int *) is third arg of <b>spank_get_item</b>.</dd>
</dl>
<dl> 
<dt><b>S_JOB_ARGV</b></dt> 
<dd>Complete job command line. Third and fourth args to <b>spank_get_item</b> are (int *, char ***).</dd>
</dl>
<p>See <b>spank.h</b> for more details.</p>
<p><b>SPANK</b> functions in the <b>local</b><b> and </b><b>allocator</b> environment should use the <b>getenv</b>, <b>setenv</b>, and <b>unsetenv</b> functions to view and modify the job's environment. <b>SPANK</b> functions in the <b>remote</b> environment should use the <b>spank_getenv</b>, <b>spank_setenv</b>, and <b>spank_unsetenv</b> functions to view and modify the job's environment. <b>spank_getenv</b> searches the job's environment for the environment variable <i>var</i> and copies the current value into a buffer <i>buf</i> of length <i>len</i>. <b>spank_setenv</b> allows a <b>SPANK</b> plugin to set or overwrite a variable in the job's environment, and <b>spank_unsetenv</b> unsets an environment variable in the job's environment. The prototypes are:</p>
<pre> spank_err_t <b>spank_getenv</b> (spank_t spank, const char *var,
		           char *buf, int len);
 spank_err_t <b>spank_setenv</b> (spank_t spank, const char *var,
		           const char *val, int overwrite);
 spank_err_t <b>spank_unsetenv</b> (spank_t spank, const char *var);</pre>

<p>These are only necessary in remote context since modifications of the standard process environment using <b>setenv</b> (3), <b>getenv</b> (3), and <b>unsetenv</b> (3) may be used in local context.</p>
<p>Functions are also available from within the <b>SPANK</b> plugins to establish environment variables to be exported to the Slurm <b>PrologSlurmctld</b>, <b>Prolog</b>, <b>Epilog</b> and <b>EpilogSlurmctld</b> programs (the so-called <b>job control</b> environment). The name of environment variables established by these calls will be prepended with the string <i>SPANK_</i> in order to avoid any security implications of arbitrary environment variable control. (After all, the job control scripts do run as root or the Slurm user.).</p>
<p>These functions are available from <b>local</b> context only.</p>
<pre>  spank_err_t <b>spank_job_control_getenv</b>(spank_t spank, const char *var,
		             char *buf, int len);
  spank_err_t <b>spank_job_control_setenv</b>(spank_t spank, const char *var,
		             const char *val, int overwrite);
  spank_err_t <b>spank_job_control_unsetenv</b>(spank_t spank, const char *var);</pre>

<p>See <b>spank.h</b> for more information.</p>
<p>Many of the described <b>SPANK</b> functions available to plugins return errors via the <b>spank_err_t</b> error type. On success, the return value will be set to <b>ESPANK_SUCCESS</b>, while on failure, the return value will be set to one of many error values defined in <b>spank.h</b>. The <b>SPANK</b> interface provides a simple function</p>
<pre>  const char * <b>spank_strerror</b>(spank_err_t err);</pre><p>which may be used to translate a <b>spank_err_t</b> value into its string representation.</p>
<p>The <b>slurm_spank_log</b> function can be used to print messages back to the user at an error level. This is to keep users from having to rely on the <b>slurm_error</b> function, which can be confusing because it prepends &quot;<b>error:</b>&quot; to every message.</p>
 <h2>SPANK OPTIONS</h2>
<p>SPANK plugins also have an interface through which they may define and implement extra job options. These options are made available to the user through Slurm commands such as <b>srun</b>(1), <b>salloc</b>(1), and <b>sbatch</b>(1). If the option is specified by the user, its value is forwarded and registered with the plugin in slurmd when the job is run. In this way, <b>SPANK</b> plugins may dynamically provide new options and functionality to Slurm.</p>
<p>Each option registered by a plugin to Slurm takes the form of a <b>struct spank_option</b> which is declared in <b>spank.h</b> as</p>
<pre>   struct spank_option {
      char *         name;
      char *         arginfo;
      char *         usage;
      int            has_arg;
      int            val;
      spank_opt_cb_f cb;
   };</pre>
<p>Where</p>

<dl> 
<dt><i>name</i></dt> 
<dd>is the name of the option. Its length is limited to <b>SPANK_OPTION_MAXLEN</b> defined in <b>spank.h</b>.</dd>
</dl>
<dl> 
<dt><i>arginfo</i></dt> 
<dd>is a description of the argument to the option, if the option does take an argument.</dd>
</dl>
<dl> 
<dt><i>usage</i></dt> 
<dd>is a short description of the option suitable for --help output.</dd>
</dl>
<dl> 
<dt><i>has_arg</i></dt> 
<dd>0 if option takes no argument, 1 if option takes an argument, and 2 if the option takes an optional argument. (See <b>getopt_long</b> (3)).</dd>
</dl>
<dl> 
<dt><i>val</i></dt> 
<dd>A plugin-local value to return to the option callback function.</dd>
</dl>
<dl> 
<dt><i>cb</i></dt> 
<dd>A callback function that is invoked when the plugin option is registered with Slurm. <b>spank_opt_cb_f</b> is typedef'd in <b>spank.h</b> as</dd>
<dd> <pre>  typedef int (*spank_opt_cb_f) (int val, const char *optarg,
		                 int remote);</pre> Where <i>val</i> is the value of the <i>val</i> field in the <b>spank_option</b> struct, <i>optarg</i> is the supplied argument if applicable, and <i>remote</i> is 0 if the function is being called from the &quot;local&quot; host (e.g. host where <b>srun</b> or <b>sbatch/salloc</b> are invoked) or 1 from the &quot;remote&quot; host (host where slurmd/slurmstepd run) but only executed by <b>slurmstepd</b> (remote context) if the option was registered for such context.</dd></dl>
<p>Plugin options may be registered with Slurm using the <b>spank_option_register</b> function. This function is only valid when called from the plugin's <b>slurm_spank_init</b> handler, and registers one option at a time. The prototype is</p>
<pre>   spank_err_t spank_option_register (spank_t sp,
		   struct spank_option *opt);</pre><p>This function will return <b>ESPANK_SUCCESS</b> on successful registration of an option, or <b>ESPANK_BAD_ARG</b> for errors including invalid spank_t handle, or when the function is not called from the <b>slurm_spank_init</b> function. All options need to be registered from all contexts in which they will be used. For instance, if an option is only used in local (srun) and remote (slurmd) contexts, then <b>spank_option_register</b> should only be called from within those contexts. For example:</p><pre>   if (spank_context() != S_CTX_ALLOCATOR)
      spank_option_register (sp, opt);</pre><p>If, however, the option is used in all contexts, the <b>spank_option_register</b> needs to be called everywhere.</p><p>In addition to <b>spank_option_register</b>, plugins may also export options to Slurm by defining a table of <b>struct spank_option</b> with the symbol name <b>spank_options</b>. This method, however, is not supported for use with <b>sbatch</b> and <b>salloc</b> (allocator context), thus the use of <b>spank_option_register</b> is preferred. When using the <b>spank_options</b> table, the final element in the array must be filled with zeros. A <b>SPANK_OPTIONS_TABLE_END</b> macro is provided in <b>spank.h</b> for this purpose.</p>
<p>When an option is provided by the user on the local side, either by command line options or by environment variables, <b>Slurm</b> will immediately invoke the option's callback with <i>remote</i>=0. This is meant for the plugin to do local sanity checking of the option before the value is sent to the remote side during job launch. If the argument the user specified is invalid, the plugin should issue an error and issue a non-zero return code from the callback. The plugin should be able to handle cases where the spank option is set multiple times through environment variables and command line options. Environment variables are processed before command line options.</p>
<p>On the remote side, options and their arguments are registered just after <b>SPANK</b> plugins are loaded and before the <b>spank_init</b> handler is called. This allows plugins to modify behavior of all plugin functionality based on the value of user-provided options.</p>
<p>As an alternative to use of an option callback and global variable, plugins can use the <b>spank_option_getopt</b> option to check for supplied options after option processing. This function has the prototype:</p>
<pre>   spank_err_t spank_option_getopt(spank_t sp,
       struct spank_option *opt, char **optargp);</pre><p>This function returns <b>ESPANK_SUCCESS</b> if the option defined in the struct spank_option <i>opt</i> has been used by the user. If <i>optargp</i> is non-NULL then it is set to any option argument passed (if the option takes an argument). The use of this method is <i>required</i> to process options in <b>job_script</b> context (<b>slurm_spank_job_prolog</b> and <b>slurm_spank_job_epilog</b>). This function is valid in the following contexts: slurm_spank_job_prolog, slurm_spank_local_user_init, slurm_spank_user_init, slurm_spank_task_init_privileged, slurm_spank_task_init, slurm_spank_task_exit, and slurm_spank_job_epilog.</p> <h2>CONFIGURATION</h2>
<p>The default <b>SPANK</b> plug-in stack configuration file is <b>plugstack.conf</b> in the same directory as <b>slurm.conf</b>(5), though this may be changed via the Slurm config parameter <i>PlugStackConfig</i>. Normally the <b>plugstack.conf</b> file should be identical on all nodes of the cluster. The config file lists <b>SPANK</b> plugins, one per line, along with whether the plugin is <i>required</i> or <i>optional</i>, and any global arguments that are to be passed to the plugin for runtime configuration. Comments are preceded with '#' and extend to the end of the line. If the configuration file is missing or empty, it will simply be ignored.</p>
<p><b>NOTE</b>: The <b>SPANK</b> plugins need to be installed on the machines that execute slurmd (compute nodes) as well as on the machines that execute job allocation utilities such as salloc, sbatch, etc (login nodes).</p>
<p>The format of each non-comment line in the configuration file is: <b></b></p>
<pre>  required/optional   plugin   arguments</pre><p>For example:</p><pre>  optional /usr/lib/slurm/test.so</pre><p>Tells <b>slurmd</b> to load the plugin <b>test.so</b> passing no arguments. If a <b>SPANK</b> plugin is <i>required</i>, then failure of any of the plugin's functions will cause <b>slurmd</b>, or the job allocator command to terminate the job, while <i>optional</i> plugins only cause a warning.</p><p>If a fully-qualified path is not specified for a plugin, then the currently configured <i>PluginDir</i> in <b>slurm.conf</b>(5) is searched.</p>
<p><b>SPANK</b> plugins are stackable, meaning that more than one plugin may be placed into the config file. The plugins will simply be called in order, one after the other, and appropriate action taken on failure given that state of the plugin's <i>optional</i> flag.</p>
<p>Additional config files or directories of config files may be included in <b>plugstack.conf</b> with the <b>include</b> keyword. The <b>include</b> keyword must appear on its own line, and takes a glob as its parameter, so multiple files may be included from one <b>include</b> line. For example, the following syntax will load all config files in the /etc/slurm/plugstack.conf.d directory, in local collation order:</p>
<pre>  include /etc/slurm/plugstack.conf.d/*</pre><p>which might be considered a more flexible method for building up a spank plugin stack.</p><p>The <b>SPANK</b> config file is re-read on each job launch, so editing the config file will not affect running jobs. However care should be taken so that a partially edited config file is not read by a launching job.</p>
 <h2>Errors</h2>
<p>When SPANK plugin results in a non-zero result, the following changes will result:</p>

<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Command</td> <td>Function </td> <td style="text-align: center;">Context </td> <td style="text-align: center;">Exitcode </td> <td style="text-align: center;">Drains Node </td> <td style="text-align: center;">Fails job</td> </tr> <tr> <td>srun </td> <td>slurm_spank_init </td> <td style="text-align: center;">local </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>srun </td> <td>slurm_spank_init_post_opt </td> <td style="text-align: center;">local </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>srun </td> <td>slurm_spank_local_user_init </td> <td style="text-align: center;">local </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>srun </td> <td>slurm_spank_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr> <td>srun </td> <td>slurm_spank_user_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr> <td>srun </td> <td>slurm_spank_task_init_privileged </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>srun </td> <td>slurm_spank_task_post_fork </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr> <td>srun </td> <td>slurm_spank_task_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>srun </td> <td>slurm_spank_task_exit </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr style="border-bottom-style: solid;"> <td>srun </td> <td>slurm_spank_exit </td> <td style="text-align: center;">local </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_init </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_init_post_opt </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_user_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_task_init_privileged </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_task_post_fork </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_task_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>salloc </td> <td>slurm_spank_task_exit </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr style="border-bottom-style: solid;"> <td>salloc </td> <td>slurm_spank_exit </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_init </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_init_post_opt </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">yes </td> <td style="text-align: center;">no</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_user_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">yes </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_task_init_privileged </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_task_post_fork </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">yes </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_task_init </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">yes</td> </tr> <tr> <td>sbatch </td> <td>slurm_spank_task_exit </td> <td style="text-align: center;">remote </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr style="border-bottom-style: solid;"> <td>sbatch </td> <td>slurm_spank_exit </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr> <td>scrontab </td> <td>slurm_spank_init </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">1 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr> <tr> <td>scrontab </td> <td>slurm_spank_exit </td> <td style="text-align: center;">allocator </td> <td style="text-align: center;">0 </td> <td style="text-align: center;">no </td> <td style="text-align: center;">no</td> </tr>
</table>
<p><b>NOTE</b>: The behavior for <b>ProctrackType=proctrack/pgid</b> may result in timeouts for <b>slurm_spank_task_post_fork</b> with <b>remote</b> context on failure.</p>
 <h2>COPYING</h2>
<p>Portions copyright (C) 2010-2022 SchedMD LLC. Copyright (C) 2006 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). CODE-OCEC-09-009. All rights reserved.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>FILES</h2>
<p><b>/etc/slurm/slurm.conf</b> - Slurm configuration file. <br/> <b>/etc/slurm/plugstack.conf</b> - SPANK configuration file. <br/> <b>/usr/include/slurm/spank.h</b> - SPANK header file.</p> <h2>SEE ALSO</h2>
<p><b>srun</b>(1), <b>slurm.conf</b>(5)</p>
