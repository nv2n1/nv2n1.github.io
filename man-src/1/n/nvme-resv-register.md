---

title: "nvme-resv-register(1)"
name: "nvme-resv-register"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-resv-register/"
description: "nvme-resv-register – Register an nvme reservation"
---

<p>nvme-resv-register – Register an nvme reservation</p> <h2>SYNOPSIS</h2>
<pre><code>nvme resv-register &lt;device&gt; [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;]
                        [--crkey=&lt;crkey&gt; | -c &lt;crkey&gt;]
                        [--nrkey=&lt;nrkey&gt; | -k &lt;nrkey&gt;]
                        [--rrega=&lt;rrega&gt; | -r &lt;rrega&gt;]
                        [--cptpl=&lt;cptpl&gt; | -p &lt;cptpl&gt;] [--iekey | -i]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Reservation Register command is used to register, unregister, or replace a reservation key.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Override the nsid field. If using the admin character device, this parameter is required.</p>
<p>-c &lt;crkey&gt;, --crkey=&lt;crkey&gt;</p>
<p>Current Reservation Key: If the Reservation Register Action is 001b (i.e., Unregister Reservation Key) or 010b (i.e., Replace Reservation Key), then this field contains the current reservation key associated with the host. For all other Reservation Register Action values, this field is reserved. The controller ignores the value of this field when the Ignore Existing Key (IEKEY) bit is set to ‘1’.</p>
<p>-k &lt;nrkey&gt;, --nrkey=&lt;nrkey&gt;</p>
<p>New Reservation Key: If the Reservation Register Action is 000b (i.e., Register Reservation Key) or 010b (i.e., Replace Reservation Key), then this field contains the new reservation key associated with the host. For all other Reservation Register Action values, this field is reserved.</p>
<p>-p &lt;cptpl&gt;, --cptpl=&lt;cptpl&gt;</p>
<p>Change Persist Through Power Loss State: This field allows the Persist Through Power Loss state associated with the namespace to be modified as a side effect of processing this command.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">No change to PTPL state</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Reserved</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Set PTPL state to ‘0’. Reservations are released and registrants are cleared on a power on.</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;">Set PTPL state to ‘1’. Reservations and registrants persist across a power loss.</td> </tr>
</table>
 <p>-r &lt;rrega&gt;, --rrega=&lt;rrega&gt;</p>
<p>Reservation Register Action: This field specifies the registration action that is performed by the command.</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">Value</td> <td style="vertical-align: top;">Definition</td> </tr> <tr> <td style="vertical-align: top;">0</td> <td style="vertical-align: top;">Register Reservation Key</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;">Unregister Reservation Key</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;">Replace Reservation Key</td> </tr> <tr> <td style="vertical-align: top;">3-7</td> <td style="vertical-align: top;">Reserved</td> </tr>
</table>
 <p>-i, --iekey</p>
<p>Ignore Existing Key: If this bit is set to a <i>1</i>, then the Current Reservation Key (CRKEY) check is disabled and the command shall succeed regardless of the CRKEY field value.</p><p>Indicator option, defaults to <i>0</i>.</p> <p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
