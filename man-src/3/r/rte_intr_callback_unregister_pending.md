---
title: "rte_intr_callback_unregister_pending(3)"
name: "rte_intr_callback_unregister_pending"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_intr_callback_unregister_pending/"
description: "rte_interrupts.h"
---

<p>rte_interrupts.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_epoll.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_INTR_INSTANCE_F_PRIVATE UINT32_C(0)
#define RTE_INTR_INSTANCE_F_SHARED RTE_BIT32(0)
#define RTE_INTR_EVENT_IN RTE_BIT32(0)
#define RTE_INTR_EVENT_ERR RTE_BIT32(1)
#define RTE_INTR_EVENT_HUP RTE_BIT32(2)
#define RTE_INTR_EVENT_RDHUP RTE_BIT32(3)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_intr_callback_fn) (void *cb_arg)
typedef void(* rte_intr_unregister_callback_fn) (struct rte_intr_handle *intr_handle, void *cb_arg)</code></pre><h3>Enumerations</h3><p>enum rte_intr_handle_type { RTE_INTR_HANDLE_UNKNOWN = 0, RTE_INTR_HANDLE_UIO, RTE_INTR_HANDLE_UIO_INTX, RTE_INTR_HANDLE_VFIO_LEGACY, RTE_INTR_HANDLE_VFIO_MSI, RTE_INTR_HANDLE_VFIO_MSIX, RTE_INTR_HANDLE_ALARM, RTE_INTR_HANDLE_EXT, RTE_INTR_HANDLE_VDEV, RTE_INTR_HANDLE_DEV_EVENT, RTE_INTR_HANDLE_VFIO_REQ, RTE_INTR_HANDLE_MAX }</p><h3>Functions</h3><pre><code>int rte_intr_callback_register (const struct rte_intr_handle *intr_handle, rte_intr_callback_fn cb, void *cb_arg)
int rte_intr_callback_unregister (const struct rte_intr_handle *intr_handle, rte_intr_callback_fn cb, void *cb_arg)
int rte_intr_callback_unregister_pending (const struct rte_intr_handle *intr_handle, rte_intr_callback_fn cb_fn, void *cb_arg, rte_intr_unregister_callback_fn ucb_fn)
int rte_intr_callback_unregister_sync (const struct rte_intr_handle *intr_handle, rte_intr_callback_fn cb, void *cb_arg)
int rte_intr_enable (const struct rte_intr_handle *intr_handle)
int rte_intr_disable (const struct rte_intr_handle *intr_handle)
int rte_intr_ack (const struct rte_intr_handle *intr_handle)
int rte_thread_is_intr (void)
struct rte_intr_handle * rte_intr_instance_alloc (uint32_t flags)
void rte_intr_instance_free (struct rte_intr_handle *intr_handle)
int rte_intr_fd_set (struct rte_intr_handle *intr_handle, int fd)
int rte_intr_fd_get (const struct rte_intr_handle *intr_handle)
int rte_intr_type_set (struct rte_intr_handle *intr_handle, enum rte_intr_handle_type type)
enum rte_intr_handle_type rte_intr_type_get (const struct rte_intr_handle *intr_handle)</code></pre><h2>Detailed Description</h2>
<p>The RTE interrupt interface provides functions to register/unregister callbacks for a specific interrupt.</p>
<p>Definition in file <b>rte_interrupts.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_INTR_INSTANCE_F_PRIVATE UINT32_C(0)</h3>
<p>Interrupt instance allocation flags</p>
<p><b>See also</b></p>
<p><b>rte_intr_instance_alloc</b> Interrupt instance will not be shared between primary and secondary processes.</p>
<p>Definition at line <b>34</b> of file <b>rte_interrupts.h</b>.</p> <h3>#define RTE_INTR_INSTANCE_F_SHARED <b>RTE_BIT32</b>(0)</h3>
<p>Interrupt instance will be shared between primary and secondary processes.</p>
<p>Definition at line <b>36</b> of file <b>rte_interrupts.h</b>.</p> <h3>#define RTE_INTR_EVENT_IN <b>RTE_BIT32</b>(0)</h3>
<p>Interrupt event flags returned by rte_intr_active_events_flags() Data available to read</p>
<p>Definition at line <b>43</b> of file <b>rte_interrupts.h</b>.</p> <h3>#define RTE_INTR_EVENT_ERR <b>RTE_BIT32</b>(1)</h3>
<p>Error condition on fd</p>
<p>Definition at line <b>44</b> of file <b>rte_interrupts.h</b>.</p> <h3>#define RTE_INTR_EVENT_HUP <b>RTE_BIT32</b>(2)</h3>
<p>Hang up / disconnect</p>
<p>Definition at line <b>45</b> of file <b>rte_interrupts.h</b>.</p> <h3>#define RTE_INTR_EVENT_RDHUP <b><a href="/docs/linux/man/3-rte_bit32/">RTE_BIT32</a></b>(3)</h3>
<p>Read hang up / disconnect</p>
<p>Definition at line <b>46</b> of file <b>rte_interrupts.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_intr_callback_fn) (void *cb_arg)</h3>
<p>Function to be registered for the specific interrupt</p>
<p>Definition at line <b>67</b> of file <b>rte_interrupts.h</b>.</p> <h3><b>typedef</b> void(* rte_intr_unregister_callback_fn) (struct rte_intr_handle *intr_handle, void *cb_arg)</h3>
<p>Function to call after a callback is unregistered. Can be used to close fd and free cb_arg.</p>
<p>Definition at line <b>73</b> of file <b>rte_interrupts.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_intr_handle_type</b></h3>
<p>The interrupt source type, e.g. UIO, VFIO, ALARM etc.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_INTR_HANDLE_UNKNOWN </i></b></dt> 
<dd>generic unknown handle</dd> 
<dt><b><i>RTE_INTR_HANDLE_UIO </i></b></dt> 
<dd>uio device handle</dd> 
<dt><b><i>RTE_INTR_HANDLE_UIO_INTX </i></b></dt> 
<dd>uio generic handle</dd> 
<dt><b><i>RTE_INTR_HANDLE_VFIO_LEGACY </i></b></dt> 
<dd>vfio device handle (legacy)</dd> 
<dt><b><i>RTE_INTR_HANDLE_VFIO_MSI </i></b></dt> 
<dd>vfio device handle (MSI)</dd> 
<dt><b><i>RTE_INTR_HANDLE_VFIO_MSIX </i></b></dt> 
<dd>vfio device handle (MSIX)</dd> 
<dt><b><i>RTE_INTR_HANDLE_ALARM </i></b></dt> 
<dd>alarm handle</dd> 
<dt><b><i>RTE_INTR_HANDLE_EXT </i></b></dt> 
<dd>external handler</dd> 
<dt><b><i>RTE_INTR_HANDLE_VDEV </i></b></dt> 
<dd>virtual device</dd> 
<dt><b><i>RTE_INTR_HANDLE_DEV_EVENT </i></b></dt> 
<dd>device event handle</dd> 
<dt><b><i>RTE_INTR_HANDLE_VFIO_REQ </i></b></dt> 
<dd>VFIO request handle</dd> 
<dt><b><i>RTE_INTR_HANDLE_MAX </i></b></dt> 
<dd>count of elements</dd>
</dl>
<p>Definition at line <b>51</b> of file <b>rte_interrupts.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_intr_callback_register (const struct rte_intr_handle * intr_handle, <b>rte_intr_callback_fn</b> cb, void * cb_arg)</h3>
<p>It registers the callback for the specific interrupt. Multiple callbacks can be registered at the same time.</p>
<p><b>Parameters</b></p>
<p><i>intr_handle</i> Pointer to the interrupt handle.
<br/>
<i>cb</i> callback address.
<br/>
<i>cb_arg</i> address of parameter for callback.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_intr_callback_unregister (const struct rte_intr_handle * intr_handle, <b>rte_intr_callback_fn</b> cb, void * cb_arg)</h3>
<p>It unregisters the callback according to the specified interrupt handle.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.
<br/>
<i>cb</i> callback address.
<br/>
<i>cb_arg</i> address of parameter for callback, (void *)-1 means to remove all registered which has the same callback address.</p>
<p><b>Returns</b></p> <ul> <li>On success, return the number of callback entities removed.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_intr_callback_unregister_pending (const struct rte_intr_handle * intr_handle, <b>rte_intr_callback_fn</b> cb_fn, void * cb_arg, <b>rte_intr_unregister_callback_fn</b> ucb_fn)</h3>
<p>Unregister the callback according to the specified interrupt handle, after it's no longer active. Fail if source is not active.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.
<br/>
<i>cb_fn</i> callback address.
<br/>
<i>cb_arg</i> address of parameter for callback, (void *)-1 means to remove all registered which has the same callback address.
<br/>
<i>ucb_fn</i> callback to call before cb is unregistered (optional). can be used to close fd and free cb_arg.</p>
<p><b>Returns</b></p> <ul> <li>On success, return the number of callback entities marked for remove.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_intr_callback_unregister_sync (const struct rte_intr_handle * intr_handle, <b>rte_intr_callback_fn</b> cb, void * cb_arg)</h3>
<p>Loop until <b>rte_intr_callback_unregister()</b> succeeds. After a call to this function, the callback provided by the specified interrupt handle is unregistered.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.
<br/>
<i>cb</i> callback address.
<br/>
<i>cb_arg</i> address of parameter for callback, (void *)-1 means to remove all registered which has the same callback address.</p>
<p><b>Returns</b></p> <ul> <li>On success, return the number of callback entities removed.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_intr_enable (const struct rte_intr_handle * intr_handle)</h3>
<p>It enables the interrupt for the specified handle.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_intr_disable (const struct rte_intr_handle * intr_handle)</h3>
<p>It disables the interrupt for the specified handle.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_intr_ack (const struct rte_intr_handle * intr_handle)</h3>
<p>It acknowledges an interrupt raised for the specified handle.</p>

<p>This function should be called at the end of each interrupt handler either from application or driver, so that currently raised interrupt is acked and further new interrupts are raised.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_thread_is_intr (void )</h3>
<p>Check if currently executing in interrupt context</p>

<p><b>Returns</b></p> <ul> <li>non zero in case of interrupt context</li> <li>zero in case of process context</li>
</ul> <h3>struct rte_intr_handle * rte_intr_instance_alloc (uint32_t flags)</h3>
<p>It allocates memory for interrupt instance. API takes flag as an argument which define from where memory should be allocated i.e. using DPDK memory management library APIs or normal heap allocation. Default memory allocation for event fds and event list array is done which can be realloced later based on size of MSIX interrupts supported by a PCI device.</p>

<p>This function should be called from application or driver, before calling any of the interrupt APIs.</p>

<p><b>Parameters</b></p>
<p><i>flags</i> See RTE_INTR_INSTANCE_F_* flags definitions.</p>
<p><b>Returns</b></p> <ul> <li>On success, address of interrupt handle.</li> <li>On failure, NULL.</li>
</ul> <h3>void rte_intr_instance_free (struct rte_intr_handle * intr_handle)</h3>
<p>Free the memory allocated for interrupt handle resources.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> Interrupt handle allocated with <b>rte_intr_instance_alloc()</b>. If intr_handle is NULL, no operation is performed.</p> <h3>int rte_intr_fd_set (struct rte_intr_handle * intr_handle, int fd)</h3>
<p>Set the fd field of interrupt handle with user provided file descriptor.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.
<br/>
<i>fd</i> file descriptor value provided by user.</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value and rte_errno is set.</li>
</ul> <h3>int rte_intr_fd_get (const struct rte_intr_handle * intr_handle)</h3>
<p>Returns the fd field of the given interrupt handle instance.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.</p>
<p><b>Returns</b></p> <ul> <li>On success, fd field.</li> <li>On failure, a negative value.</li>
</ul> <h3>int rte_intr_type_set (struct rte_intr_handle * intr_handle, enum <b>rte_intr_handle_type</b> type)</h3>
<p>Set the type field of interrupt handle with user provided interrupt type.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.
<br/>
<i>type</i> interrupt type</p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value and rte_errno is set.</li>
</ul> <h3>enum <b>rte_intr_handle_type</b> rte_intr_type_get (const struct rte_intr_handle * intr_handle)</h3>
<p>Returns the type field of the given interrupt handle instance.</p>

<p><b>Parameters</b></p>
<p><i>intr_handle</i> pointer to the interrupt handle.</p>
<p><b>Returns</b></p> <ul> <li>On success, interrupt type</li> <li>On failure, RTE_INTR_HANDLE_UNKNOWN.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
