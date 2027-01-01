---
title: "probe::signal.send.return(3)"
name: "probe-signal-send-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-send-return/"
description: "probe::signal.send.return – Signal being sent to a process completed (deprecated in SystemTap 2.1)"
---

<p>probe::signal.send.return – Signal being sent to a process completed (deprecated in SystemTap 2.1)</p> <h2>SYNOPSIS</h2>
<pre><code>signal.send.return </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>The name of the function used to send out the signal</p>
<p><i>send2queue</i></p>
<p>Indicates whether the sent signal was sent to an existing sigqueue</p>
<p><i>shared</i></p>
<p>Indicates whether the sent signal is shared by the thread group.</p>
<p><i>retstr</i></p>
<p>The return value to either __group_send_sig_info, specific_send_sig_info, send_sigqueue, or posixtimer_send_sigqueue</p> <h2>CONTEXT</h2>
<p>The signal's sender. (correct?)</p> <h2>DESCRIPTION</h2>
<p>Possible __group_send_sig_info and specific_send_sig_info return values are as follows;</p>
<p>0 -- The signal is successfully sent to a process, which means that, (1) the signal was ignored by the receiving process, (2) this is a non-RT signal and the system already has one queued, and (3) the signal was successfully added to the sigqueue of the receiving process.</p>
<p>-EAGAIN -- The sigqueue of the receiving process is overflowing, the signal was RT, and the signal was sent by a user using something other than <b>kill</b>.</p>
<p>Possible send_group_sigqueue, send_sigqueue, and posixtimer_send_sigqueue return values are as follows;</p>
<p>0 -- The signal was either successfully added into the sigqueue of the receiving process, or a SI_TIMER entry is already queued (in which case, the overrun count will be simply incremented).</p>
<p>1 -- The signal was ignored by the receiving process.</p>
<p>-1 -- (send_sigqueue / posixtimer_send_sigqueue only) The task was marked exiting, allowing * posix_timer_event to redirect it to the group leader.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
