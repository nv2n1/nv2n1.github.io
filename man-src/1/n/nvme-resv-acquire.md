---

title: "nvme-resv-acquire(1)"
name: "nvme-resv-acquire"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-resv-acquire/"
description: "nvme-resv-acquire – Acquire an nvme reservation"
---

<p>nvme-resv-acquire – Acquire an nvme reservation</p> <h2>SYNOPSIS</h2>
<pre><code>nvme resv-acquire &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--crkey=&lt;crkey&gt; | -c &lt;crkey&gt;]
                        [--prkey=&lt;prkey&gt; | -p &lt;prkey&gt;]
                        [--rtype=&lt;rtype&gt; | -t &lt;rtype&gt;]
                        [--racqa=&lt;racqa&gt; | -a &lt;racqa&gt;] [--iekey | -i]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Reservation Acquire command is used to acquire a reservation on a namespace, preempt a reservation held on a namespace, and abort a reservation held on a namespace.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Override the nsid field. If using the admin character device, this parameter is required.</p>
<p>-c &lt;crkey&gt;, --crkey=&lt;crkey&gt;</p>
<p>Current Reservation Key: The field specifies the current reservation key associated with the host. If the IEKEY bit is set to ‘1’ in the command, then the CRKEY check succeeds regardless of the value in this field.</p>
<p>-p &lt;prkey&gt;, --prkey=&lt;prkey&gt;</p>
<p>Preempt Reservation Key: If the Reservation Acquire Action is set to 001b (i.e., Preempt) or 010b (i.e., Preempt and Abort), then this field specifies the reservation key to be unregistered from the namespace. For all other Reservation Acquire Action values, this field is reserved.</p>
<p>-t &lt;rtype&gt;, --rtype=&lt;rtype&gt;</p>
<p>Reservation Type: This field specifies the type of reservation to be created.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0h</td> <td style="vertical-align: top;">Reserved</td> </tr> <tr> <td style="vertical-align: top;">1h</td> <td style="vertical-align: top;">Write Exclusive Reservation</td> </tr> <tr> <td style="vertical-align: top;">2h</td> <td style="vertical-align: top;">Exclusive Access Reservation</td> </tr> <tr> <td style="vertical-align: top;">3h</td> <td style="vertical-align: top;">Write Exclusive - Registrants Only Reservation</td> </tr> <tr> <td style="vertical-align: top;">4h</td> <td style="vertical-align: top;">Exclusive Access - Registrants Only Reservation</td> </tr> <tr> <td style="vertical-align: top;">5h</td> <td style="vertical-align: top;">Write Exclusive - All Registrants Reservation</td> </tr> <tr> <td style="vertical-align: top;">6h</td> <td style="vertical-align: top;">Exclusive Access - All Registrants Reservation</td> </tr> <tr> <td style="vertical-align: top;">07h-FFh</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <p>-a &lt;racqa&gt;, --racqa=&lt;racqa&gt;</p>
<p>Reservation Acquire Action: This field specifies the action that is performed by the command.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Acquire</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Preempt</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Preempt and Abort</td> </tr> <tr> <td style="vertical-align: top;">3-7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <p>-i, --iekey</p>
<p>Ignore Existing Key: If this bit is set to a <i>1</i>, then the Current Reservation Key (CRKEY) check is disabled and the command shall succeed regardless of the CRKEY field value.</p><p>Indicator option, defaults to <i>0</i>.</p> <p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>--timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
