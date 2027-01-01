---
title: "fi_cntr_open(3)"
name: "fi_cntr_open"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fi_cntr_open/"
description: "fi_cntr – Completion and event counter operations"
---

<p>fi_cntr – Completion and event counter operations</p>
<dl> 
<dt>fi_cntr_open / fi_close</dt> 
<dd>Allocate/free a counter</dd> 
<dt>fi_cntr_read</dt> 
<dd>Read the current value of a counter</dd> 
<dt>fi_cntr_readerr</dt> 
<dd>Reads the number of operations which have completed in error.</dd> 
<dt>fi_cntr_add</dt> 
<dd>Increment a counter by a specified value</dd> 
<dt>fi_cntr_set</dt> 
<dd>Set a counter to a specified value</dd> 
<dt>fi_cntr_wait</dt> 
<dd>Wait for a counter to be greater or equal to a threshold value</dd>
</dl> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;rdma/fi_domain.h&gt;
int fi_cntr_open(struct fid_domain *domain, struct fi_cntr_attr *attr,
    struct fid_cntr **cntr, void *context);
int fi_close(struct fid *cntr);
uint64_t fi_cntr_read(struct fid_cntr *cntr);
uint64_t fi_cntr_readerr(struct fid_cntr *cntr);
int fi_cntr_add(struct fid_cntr *cntr, uint64_t value);
int fi_cntr_adderr(struct fid_cntr *cntr, uint64_t value);
int fi_cntr_set(struct fid_cntr *cntr, uint64_t value);
int fi_cntr_seterr(struct fid_cntr *cntr, uint64_t value);
int fi_cntr_wait(struct fid_cntr *cntr, uint64_t threshold,
    int timeout);
    </pre> </dd>
</dl><h2>ARGUMENTS</h2>
<dl> 
<dt><i>domain</i></dt> 
<dd>Fabric domain</dd> 
<dt><i>cntr</i></dt> 
<dd>Fabric counter</dd> 
<dt><i>attr</i></dt> 
<dd>Counter attributes</dd> 
<dt><i>context</i></dt> 
<dd>User specified context associated with the counter</dd> 
<dt><i>value</i></dt> 
<dd>Value to increment or set counter</dd> 
<dt><i>threshold</i></dt> 
<dd>Value to compare counter against</dd> 
<dt><i>timeout</i></dt> 
<dd>Time in milliseconds to wait. A negative value indicates infinite timeout.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Counters record the number of requested operations that have completed. Counters can provide a light-weight completion mechanism by allowing the suppression of CQ completion entries. They are useful for applications that only need to know the number of requests that have completed, and not details about each request. For example, counters may be useful for implementing credit based flow control or tracking the number of remote processes that have responded to a request.</p>
<p>Counters typically only count successful completions. However, if an operation completes in error, it may increment an associated error value. That is, a counter actually stores two distinct values, with error completions updating an error specific value.</p>
<p>Counters are updated following the completion event semantics defined in fi_cq(3). The timing of the update is based on the type of transfer and any specified operation flags.</p> <h3>fi_cntr_open</h3>
<p>fi_cntr_open allocates a new fabric counter. The properties and behavior of the counter are defined by struct fi_cntr_attr.</p>
<dl> 
 
<dd> <pre>struct fi_cntr_attr {
    enum fi_cntr_events  events;    /* type of events to count */
    enum fi_wait_obj     wait_obj;  /* requested wait object */
    struct fid_wait     *wait_set;  /* optional wait set, deprecated */
    uint64_t             flags;     /* operation flags */
};
    </pre> </dd>
</dl>
<dl> 
<dt><i>events</i></dt> 
<dd>A counter captures different types of events. The specific type which is to counted are one of the following:</dd> 
<dt>- <i>FI_CNTR_EVENTS_COMP</i></dt> 
<dd>The counter increments for every successful completion that occurs on an associated bound endpoint. The type of completions – sends and/or receives – which are counted may be restricted using control flags when binding the counter and the endpoint. Counters increment on all successful completions, separately from whether the operation generates an entry in an event queue.</dd> 
<dt>- <i>FI_CNTR_EVENTS_BYTES</i></dt> 
<dd>The counter is incremented by the number of user bytes, excluding any CQ data, transferred in a transport message upon reaching the specified completion semantic. For initiator side counters, the count reflects the size of the requested transfer and is updated after the message reaches the desired completion level (FI_INJECT_COMPLETE, FI_TRANSMIT_COMPLETE, etc.). For send and write operations, the count reflects the number of bytes transferred to the peer. For read operations, the count reflects the number of bytes returned in a read response. Operations which may both write and read data, such as atomics, behave as read operations at the initiator, but writes at the target. For target side counters, the count reflects the size of received user data and is incremented subject to target side completion semantics. In most cases, this indicates FI_DELIVERY_COMPLETE, but may differ when accessing device memory (HMEM). On error, the tranfer size is not applied to the error field, that field is increment by 1. The FI_COLLECTIVE transfer type is not supported.</dd> 
<dt><i>wait_obj</i></dt> 
<dd>Counters may be associated with a specific wait object. Wait objects allow applications to block until the wait object is signaled, indicating that a counter has reached a specific threshold. Users may use fi_control to retrieve the underlying wait object associated with a counter, in order to use it in other system calls. The following values may be used to specify the type of wait object associated with a counter: FI_WAIT_NONE, FI_WAIT_UNSPEC, FI_WAIT_SET, FI_WAIT_FD, FI_WAIT_MUTEX_COND (deprecated), and FI_WAIT_YIELD. The default is FI_WAIT_NONE.</dd> 
<dt>- <i>FI_WAIT_NONE</i></dt> 
<dd>Used to indicate that the user will not block (wait) for events on the counter.</dd> 
<dt>- <i>FI_WAIT_UNSPEC</i></dt> 
<dd>Specifies that the user will only wait on the counter using fabric interface calls, such as fi_cntr_wait. In this case, the underlying provider may select the most appropriate or highest performing wait object available, including custom wait mechanisms. Applications that select FI_WAIT_UNSPEC are not guaranteed to retrieve the underlying wait object.</dd> 
<dt>- <i>FI_WAIT_SET</i> (deprecated)</dt> 
<dd>Indicates that the event counter should use a wait set object to wait for events. If specified, the wait_set field must reference an existing wait set object.</dd> 
<dt>- <i>FI_WAIT_FD</i></dt> 
<dd>Indicates that the counter should use a file descriptor as its wait mechanism. A file descriptor wait object must be usable in select, poll, and epoll routines. However, a provider may signal an FD wait object by marking it as readable, writable, or with an error.</dd> 
<dt>- <i>FI_WAIT_MUTEX_COND</i> (deprecated)</dt> 
<dd>Specifies that the counter should use a pthread mutex and cond variable as a wait object.</dd> 
<dt>- <i>FI_WAIT_YIELD</i></dt> 
<dd>Indicates that the counter will wait without a wait object but instead yield on every wait. Allows usage of fi_cntr_wait through a spin.</dd> 
<dt><i>wait_set</i> (deprecated)</dt> 
<dd>If wait_obj is FI_WAIT_SET, this field references a wait object to which the event counter should attach. When an event is added to the event counter, the corresponding wait set will be signaled if all necessary conditions are met. The use of a wait_set enables an optimized method of waiting for events across multiple event counters. This field is ignored if wait_obj is not FI_WAIT_SET.</dd> 
<dt><i>flags</i></dt> 
<dd>Flags are reserved for future use, and must be set to 0.</dd>
</dl> <h3>fi_close</h3>
<p>The fi_close call releases all resources associated with a counter. When closing the counter, there must be no opened endpoints, transmit contexts, receive contexts or memory regions associated with the counter. If resources are still associated with the counter when attempting to close, the call will return -FI_EBUSY.</p> <h3>fi_cntr_control</h3>
<p>The fi_cntr_control call is used to access provider or implementation specific details of the counter. Access to the counter should be serialized across all calls when fi_cntr_control is invoked, as it may redirect the implementation of counter operations. The following control commands are usable with a counter:</p>
<dl> 
<dt><i>FI_GETOPSFLAG (uint64_t *)</i></dt> 
<dd>Returns the current default operational flags associated with the counter.</dd> 
<dt><i>FI_SETOPSFLAG (uint64_t *)</i></dt> 
<dd>Modifies the current default operational flags associated with the counter.</dd> 
<dt><i>FI_GETWAIT (void **)</i></dt> 
<dd>This command allows the user to retrieve the low-level wait object associated with the counter. The format of the wait-object is specified during counter creation, through the counter attributes. See fi_eq.3 for addition details using control with FI_GETWAIT.</dd>
</dl> <h3>fi_cntr_read</h3>
<p>The fi_cntr_read call returns the current value of the counter.</p> <h3>fi_cntr_readerr</h3>
<p>The read error call returns the number of operations that completed in error and were unable to update the counter.</p> <h3>fi_cntr_add</h3>
<p>This adds the user-specified value to the counter.</p> <h3>fi_cntr_adderr</h3>
<p>This adds the user-specified value to the error value of the counter.</p> <h3>fi_cntr_set</h3>
<p>This sets the counter to the specified value.</p> <h3>fi_cntr_seterr</h3>
<p>This sets the error value of the counter to the specified value.</p> <h3>fi_cntr_wait</h3>
<p>This call may be used to wait until the counter reaches the specified threshold, or until an error or timeout occurs. Upon successful return from this call, the counter will be greater than or equal to the input threshold value.</p>
<p>If an operation associated with the counter encounters an error, it will increment the error value associated with the counter. Any change in a counter’s error value will unblock any thread inside fi_cntr_wait.</p>
<p>If the call returns due to timeout, -FI_ETIMEDOUT will be returned. The error value associated with the counter remains unchanged.</p>
<p>It is invalid for applications to call this function if the counter has been configured with a wait object of FI_WAIT_NONE or FI_WAIT_SET.</p> <h2>RETURN VALUES</h2>
<p>Returns 0 on success. On error, a negative value corresponding to fabric errno is returned.</p>
<dl> 
<dt>fi_cntr_read / fi_cntr_readerr</dt> 
<dd>Returns the current value of the counter.</dd>
</dl>
<p>Fabric errno values are defined in rdma/fi_errno.h.</p> <h2>NOTES</h2>
<p>In order to support a variety of counter implementations, updates made to counter values (e.g. fi_cntr_set or fi_cntr_add) may not be immediately visible to counter read operations (i.e. fi_cntr_read or fi_cntr_readerr). A small, but undefined, delay may occur between the counter changing and the reported value being updated. However, a final updated value will eventually be reflected in the read counter value.</p>
<p>Additionally, applications should ensure that the value of a counter is stable and not subject to change prior to calling fi_cntr_set or fi_cntr_seterr. Otherwise, the resulting value of the counter after fi_cntr_set / fi_cntr_seterr is undefined, as updates to the counter may be lost. A counter value is considered stable if all previous updates using fi_cntr_set / fi_cntr_seterr and results of related operations are reflected in the observed value of the counter.</p> <h2>SEE ALSO</h2>
<p>fi_getinfo(3), fi_endpoint(3), fi_domain(3), fi_eq(3), fi_poll(3)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>
