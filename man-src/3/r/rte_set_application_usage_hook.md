---
title: "rte_set_application_usage_hook(3)"
name: "rte_set_application_usage_hook"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_set_application_usage_hook/"
description: "rte_eal.h"
---

<p>rte_eal.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdalign.h&gt;
#include &lt;stdint.h&gt;
#include &lt;time.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_per_lcore.h&gt;
#include &lt;rte_uuid.h&gt;
#include &lt;rte_pci_dev_feature_defs.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_MAGIC 19820526</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_mp_t) (const struct rte_mp_msg *msg, const void *peer)
typedef int(* rte_mp_async_reply_t) (const struct rte_mp_msg *request, const struct rte_mp_reply *reply)
typedef void(* rte_usage_hook_t) (const char *prgname)</code></pre><h3>Enumerations</h3><p>enum rte_proc_type_t enum rte_iova_mode</p><h3>Functions</h3><pre><code>enum rte_proc_type_t rte_eal_process_type (void)
int rte_eal_iopl_init (void)
int rte_eal_init (int argc, char **argv)
int rte_eal_cleanup (void)
int rte_eal_primary_proc_alive (const char *config_file_path)
bool rte_mp_disable (void)
int rte_mp_action_register (const char *name, rte_mp_t action)
void rte_mp_action_unregister (const char *name)
int rte_mp_sendmsg (struct rte_mp_msg *msg)
int rte_mp_request_sync (struct rte_mp_msg *req, struct rte_mp_reply *reply, const struct timespec *ts)
int rte_mp_request_async (struct rte_mp_msg *req, const struct timespec *ts, rte_mp_async_reply_t clb)
int rte_mp_reply (struct rte_mp_msg *msg, const char *peer)
rte_usage_hook_t rte_set_application_usage_hook (rte_usage_hook_t usage_func)
int rte_eal_has_hugepages (void)
int rte_eal_has_pci (void)
int rte_eal_create_uio_dev (void)
enum rte_intr_mode rte_eal_vfio_intr_mode (void)
void rte_eal_vfio_get_vf_token (rte_uuid_t vf_token)
int rte_sys_gettid (void)
static int rte_gettid (void)
__rte_internal uint64_t rte_eal_get_baseaddr (void)
enum rte_iova_mode rte_eal_iova_mode (void)
const char * rte_eal_mbuf_user_pool_ops (void)
const char * rte_eal_get_runtime_dir (void)</code></pre><h2>Detailed Description</h2>
<p>EAL Configuration API</p>
<p>Definition in file <b>rte_eal.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MAGIC 19820526</h3>
<p>Magic number written by the main partition when ready.</p>
<p>Definition at line <b>29</b> of file <b>rte_eal.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_mp_t) (const struct rte_mp_msg *msg, const void *peer)</h3>
<p>Action function typedef used by other components.</p>

<p>As we create socket channel for primary/secondary communication, use this function typedef to register action for coming messages.</p>

<p><b>Note</b></p>
<p>When handling IPC request callbacks, the reply must be sent even in cases of error handling. Simply returning success or failure will <i>not</i> send a response to the requestor. Implementation of error signalling mechanism is up to the application.</p>
<p>No memory allocations should take place inside the callback.</p> <p>Definition at line <b>189</b> of file <b>rte_eal.h</b>.</p> <h3><b>typedef</b> int(* rte_mp_async_reply_t) (const struct rte_mp_msg *request, const struct rte_mp_reply *reply)</h3>
<p>Asynchronous reply function typedef used by other components.</p>

<p>As we create socket channel for primary/secondary communication, use this function typedef to register action for coming responses to asynchronous requests.</p>

<p><b>Note</b></p>
<p>When handling IPC request callbacks, the reply must be sent even in cases of error handling. Simply returning success or failure will <i>not</i> send a response to the requestor. Implementation of error signalling mechanism is up to the application.</p>
<p>No memory allocations should take place inside the callback.</p> <p>Definition at line <b>205</b> of file <b>rte_eal.h</b>.</p> <h3><b>typedef</b> void(* rte_usage_hook_t) (const char *prgname)</h3>
<p>Usage function typedef used by the application usage function.</p>

<p>Use this function typedef to define and call <b>rte_set_application_usage_hook()</b> routine.</p>
<p>Definition at line <b>351</b> of file <b>rte_eal.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_proc_type_t</b></h3>
<p>The type of process in a linux, multi-process setup</p>
<p>Definition at line <b>34</b> of file <b>rte_eal.h</b>.</p> <h3>enum <b>rte_iova_mode</b></h3>
<p>IOVA mapping mode.</p>

<p>IOVA mapping mode is iommu programming mode of a device. That device (for example: IOMMU backed DMA device) based on <b>rte_iova_mode</b> will generate physical or virtual address.</p>
<p>Definition at line <b>462</b> of file <b>rte_eal.h</b>.</p> <h2>Function Documentation</h2> <h3>enum <b>rte_proc_type_t</b> rte_eal_process_type (void )</h3>
<p>Get the process type in a multi-process setup</p>

<p><b>Returns</b></p>
<p>The process type</p> <h3>int rte_eal_iopl_init (void )</h3>
<p>Request iopl privilege for all RPL.</p>

<p>This function should be called by pmds which need access to ioports.</p>

<p><b>Returns</b></p> <ul> <li>On success, returns 0.</li> <li>On failure, returns -1.</li>
</ul> <h3>int rte_eal_init (int argc, char ** argv)</h3>
<p>Initialize the Environment Abstraction Layer (EAL).</p>

<p>This function is to be executed on the MAIN lcore only, as soon as possible in the application's main() function. It puts the WORKER lcores in the WAIT state.</p>

<p><b>Parameters</b></p>
<p><i>argc</i> A non-negative value. If it is greater than 0, the array members for argv[0] through argv[argc] (non-inclusive) shall contain pointers to strings.
<br/>
<i>argv</i> An array of strings. The contents of the array, as well as the strings which are pointed to by the array, may be modified by this function. The program name pointer argv[0] is copied into the last parsed argv so that argv[0] is still the same after deducing the parsed arguments.</p>
<p><b>Returns</b></p> <ul> <li>On success, the number of parsed arguments, which is greater or equal to zero. After the call to <b>rte_eal_init()</b>, all arguments argv[x] with x &lt; ret may have been modified by this function call and should not be further interpreted by the application. The EAL does not take any ownership of the memory used for either the argv array, or its members.</li> <li>On failure, -1 and rte_errno is set to a value indicating the cause for failure. In some instances, the application will need to be restarted as part of clearing the issue.</li>
</ul> <p>Error codes returned via rte_errno: EACCES indicates a permissions issue.</p>

<p>EAGAIN indicates either a bus or system resource was not available, setup may be attempted again.</p>

<p>EALREADY indicates that the rte_eal_init function has already been called, and cannot be called again.</p>

<p>EFAULT indicates the tailq configuration name was not found in memory configuration.</p>

<p>EINVAL indicates invalid parameters were passed as argv/argc.</p>

<p>ENOMEM indicates failure likely caused by an out-of-memory condition.</p>

<p>ENODEV indicates memory setup issues.</p>

<p>ENOTSUP indicates that the EAL cannot initialize on this system.</p>

<p>EPROTO indicates that the PCI bus is either not present, or is not readable by the eal.</p>

<p>ENOEXEC indicates that a service core failed to launch successfully.</p> <h3>int rte_eal_cleanup (void )</h3>
<p>Clean up the Environment Abstraction Layer (EAL)</p>

<p>This function must be called to release any internal resources that EAL has allocated during <b>rte_eal_init()</b>. After this call, no DPDK function calls may be made. It is expected that common usage of this function is to call it just before terminating the process.</p>

<p><b>Returns</b></p> <ul> <li>0 Successfully released all internal EAL resources.</li> <li>-EFAULT There was an error in releasing all resources.</li>
</ul> <h3>int rte_eal_primary_proc_alive (const char * config_file_path)</h3>
<p>Check if a primary process is currently alive</p>

<p>This function returns true when a primary process is currently active.</p>

<p><b>Parameters</b></p>
<p><i>config_file_path</i> The config_file_path argument provided should point at the location that the primary process will create its config file. If NULL, the default config file path is used.</p>
<p><b>Returns</b></p> <ul> <li>If alive, returns 1.</li> <li>If dead, returns 0.</li>
</ul> <h3>bool rte_mp_disable (void )</h3>
<p>Disable multiprocess.</p>

<p>This function can be called to indicate that multiprocess won't be used for the rest of the application life.</p>

<p><b>Returns</b></p> <ul> <li>true if called from a primary process that had no secondary processes attached,</li> <li>false, otherwise.</li>
</ul> <h3>int rte_mp_action_register (const char * name, <b>rte_mp_t</b> action)</h3>
<p>Register an action function for primary/secondary communication.</p>

<p>Call this function to register an action, if the calling component wants to response the messages from the corresponding component in its primary process or secondary processes.</p>

<p><b>Note</b></p>
<p>IPC may be unsupported in certain circumstances, so caller should check for ENOTSUP error.</p>
<p><b>Parameters</b></p>
<p><i>name</i> The name argument plays as the nonredundant key to find the action.
<br/>
<i>action</i> The action argument is the function pointer to the action function.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>(&lt;0) on failure.</li>
</ul> <h3>void rte_mp_action_unregister (const char * name)</h3>
<p>Unregister an action function for primary/secondary communication.</p>

<p>Call this function to unregister an action if the calling component does not want to response the messages from the corresponding component in its primary process or secondary processes.</p>

<p><b>Note</b></p>
<p>IPC may be unsupported in certain circumstances, so caller should check for ENOTSUP error.</p>
<p><b>Parameters</b></p>
<p><i>name</i> The name argument plays as the nonredundant key to find the action.</p> <h3>int rte_mp_sendmsg (struct rte_mp_msg * msg)</h3>
<p>Send a message to the peer process.</p>

<p>This function will send a message which will be responded by the action identified by name in the peer process.</p>

<p><b>Parameters</b></p>
<p><i>msg</i> The msg argument contains the customized message.</p>
<p><b>Returns</b></p> <ul> <li>On success, return 0.</li> <li>On failure, return -1, and the reason will be stored in rte_errno.</li>
</ul> <h3>int rte_mp_request_sync (struct rte_mp_msg * req, struct rte_mp_reply * reply, const struct timespec * ts)</h3>
<p>Send a request to the peer process and expect a reply.</p>

<p>This function sends a request message to the peer process, and will block until receiving reply message from the peer process.</p>

<p><b>Note</b></p>
<p>The caller is responsible to free reply-&gt;replies.</p>
<p>This API must not be used inside memory-related or IPC callbacks, and no memory allocations should take place inside such callback.</p>

<p>IPC may be unsupported in certain circumstances, so caller should check for ENOTSUP error.</p> <p><b>Parameters</b></p>
<p><i>req</i> The req argument contains the customized request message.
<br/>
<i>reply</i> The reply argument will be for storing all the replied messages; the caller is responsible for free reply-&gt;msgs.
<br/>
<i>ts</i> The ts argument specifies how long we can wait for the peer(s) to reply.</p>
<p><b>Returns</b></p> <ul> <li>On success, return 0.</li> <li>On failure, return -1, and the reason will be stored in rte_errno.</li>
</ul> <h3>int rte_mp_request_async (struct rte_mp_msg * req, const struct timespec * ts, <b>rte_mp_async_reply_t</b> clb)</h3>
<p>Send a request to the peer process and expect a reply in a separate callback.</p>

<p>This function sends a request message to the peer process, and will not block. Instead, reply will be received in a separate callback.</p>

<p><b>Note</b></p>
<p>IPC may be unsupported in certain circumstances, so caller should check for ENOTSUP error.</p>
<p><b>Parameters</b></p>
<p><i>req</i> The req argument contains the customized request message.
<br/>
<i>ts</i> The ts argument specifies how long we can wait for the peer(s) to reply.
<br/>
<i>clb</i> The callback to trigger when all responses for this request have arrived.</p>
<p><b>Returns</b></p> <ul> <li>On success, return 0.</li> <li>On failure, return -1, and the reason will be stored in rte_errno.</li>
</ul> <h3>int rte_mp_reply (struct rte_mp_msg * msg, const char * peer)</h3>
<p>Send a reply to the peer process.</p>

<p>This function will send a reply message in response to a request message received previously.</p>

<p><b>Note</b></p>
<p>When handling IPC request callbacks, the reply must be sent even in cases of error handling. Simply returning success or failure will <i>not</i> send a response to the requestor. Implementation of error signalling mechanism is up to the application.</p>
<p><b>Parameters</b></p>
<p><i>msg</i> The msg argument contains the customized message.
<br/>
<i>peer</i> The peer argument is the pointer to the peer socket path.</p>
<p><b>Returns</b></p> <ul> <li>On success, return 0.</li> <li>On failure, return -1, and the reason will be stored in rte_errno.</li>
</ul> <h3><b>rte_usage_hook_t</b> rte_set_application_usage_hook (<b>rte_usage_hook_t</b> usage_func)</h3>
<p>Add application usage routine callout from the eal_usage() routine.</p>

<p>This function allows the application to include its usage message in the EAL system usage message. The routine <b>rte_set_application_usage_hook()</b> needs to be called before the <b>rte_eal_init()</b> routine in the application.</p>

<p>This routine is optional for the application and will behave as if the set routine was never called as the default behavior.</p>

<p><b>Parameters</b></p>
<p><i>usage_func</i> The func argument is a function pointer to the application usage routine. Called function is defined using <b>rte_usage_hook_t</b> typedef, which is of the form void rte_usage_func(const char * prgname).</p>
<p>Calling this routine with a NULL value will reset the usage hook routine and return the current value, which could be NULL.</p>
<p><b>Returns</b></p> 
<dl> 
<dt>•</dt> 
<dd>Returns the current value of the rte_application_usage pointer to allow the caller to daisy chain the usage routines if needing more then one.</dd>
</dl> <h3>int rte_eal_has_hugepages (void )</h3>
<p>Whether EAL is using huge pages (disabled by --no-huge option). The no-huge mode is not compatible with all drivers or features.</p>

<p><b>Returns</b></p>
<p>Nonzero if hugepages are enabled.</p> <h3>int rte_eal_has_pci (void )</h3>
<p>Whether EAL is using PCI bus. Disabled by --no-pci option.</p>

<p><b>Returns</b></p>
<p>Nonzero if the PCI bus is enabled.</p> <h3>int rte_eal_create_uio_dev (void )</h3>
<p>Whether the EAL was asked to create UIO device.</p>

<p><b>Returns</b></p>
<p>Nonzero if true.</p> <h3>enum rte_intr_mode rte_eal_vfio_intr_mode (void )</h3>
<p>The user-configured vfio interrupt mode.</p>

<p><b>Returns</b></p>
<p>Interrupt mode configured with the command line, RTE_INTR_MODE_NONE by default.</p> <h3>void rte_eal_vfio_get_vf_token (<b>rte_uuid_t</b> vf_token)</h3>
<p>Copy the user-configured vfio VF token.</p>

<p><b>Parameters</b></p>
<p><i>vf_token</i> vfio VF token configured with the command line is copied into this parameter, zero uuid by default.</p> <h3>int rte_sys_gettid (void )</h3>
<p>A wrap API for syscall gettid.</p>

<p><b>Returns</b></p>
<p>On success, returns the thread ID of calling process. It is always successful.</p> <h3>int rte_gettid (void ) [inline], [static]</h3>
<p>Get system unique thread id.</p>

<p><b>Returns</b></p>
<p>On success, returns the thread ID of calling process. It is always successful.</p>
<p>Definition at line <b>439</b> of file <b>rte_eal.h</b>.</p> <h3>__rte_internal uint64_t rte_eal_get_baseaddr (void )</h3>
<p>Get the OS-specific EAL base address.</p>

<p><b>Returns</b></p>
<p>The base address.</p> <h3>enum <b>rte_iova_mode</b> rte_eal_iova_mode (void )</h3>
<p>Get the iova mode</p>

<p><b>Returns</b></p>
<p>enum <b>rte_iova_mode</b> value.</p> <h3>const char * rte_eal_mbuf_user_pool_ops (void )</h3>
<p>Get user provided pool ops name for mbuf</p>

<p><b>Returns</b></p>
<p>returns user provided pool ops name.</p> <h3>const char * rte_eal_get_runtime_dir (void )</h3>
<p>Get the runtime directory of DPDK</p>

<p><b>Returns</b></p>
<p>The runtime directory path of DPDK</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
