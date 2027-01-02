---
title: "hal_signal_delete(3)"
name: "hal_signal_delete"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_signal_delete/"
description: "hal_signal_new, hal_signal_delete, hal_link, hal_unlink – Manipulate HAL signals"
---

<p>hal_signal_new, hal_signal_delete, hal_link, hal_unlink – Manipulate HAL signals</p>
 <h2>SYNTAX</h2>
<p>int hal_signal_new(const char *<i>signal_name</i>, hal_type_t <i>type</i>)</p>

<p>int hal_signal_delete(const char *<i>signal_name</i>)</p>

<p>int hal_link(const char *<i>pin_name</i>, const char *<i>signal_name</i>)</p>

<p>int hal_unlink(const char *<i>pin_name</i>)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>signal_name</i></dt> 
<dd>The name of the signal  </dd> 
<dt><i>pin_name</i></dt> 
<dd>The name of the pin  </dd> 
<dt><i>type</i></dt> 
<dd>The type of the signal, as specified in <b>hal_type_t(3hal)</b>.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>hal_signal_new</b> creates a new signal object. Once a signal has been created, pins can be linked to it with <b>hal_link</b>. The signal object contains the actual storage for the signal data. Pin objects linked to the signal have pointers that point to the data. 'name' is the name of the new signal. It may be no longer than HAL_NAME_LEN characters. If there is already a signal with the same name the call will fail.</p>
<p><b>hal_link</b> links a pin to a signal. If the pin is already linked to the desired signal, the command succeeds. If the pin is already linked to some other signal, it is an error. In either case, the existing connection is not modified. (Use 'hal_unlink' to break an existing connection.) If the signal already has other pins linked to it, they are unaffected - one signal can be linked to many pins, but a pin can be linked to only one signal.</p>
<p><b>hal_unlink</b> unlinks any signal from the specified pin.</p>
<p><b>hal_signal_delete</b> deletes a signal object. Any pins linked to the object are unlinked.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
 <h2>SEE ALSO</h2>
<p><b>hal_type_t(3hal)</b></p>
