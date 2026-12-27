---
title: "pcilmr(8)"
name: "pcilmr"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pcilmr/"
description: "pcilmr – margin PCIe Links"
---

<p>pcilmr – margin PCIe Links</p> <h2>SYNOPSIS</h2>
<pre><code>pcilmr [--margin] [&lt;common options&gt;] &lt;link port&gt; [&lt;link options&gt;] [&lt;link port&gt; [&lt;link options&gt;] ...]
pcilmr --full [&lt;common options&gt;]
pcilmr --scan</code></pre><h2>CONFIGURATION</h2>
<p>List of the requirements for links and system settings to run the margining test.</p>
<p><b>BIOS settings</b> (depends on the system, relevant for server baseboards with Xeon CPUs):</p>
<dl> 
<dt>•</dt> 
<dd>Turn off PCIe Leaky Bucket Feature, Re-Equalization and Link Degradation;</dd> 
<dt>•</dt> 
<dd>Set Error Thresholds to 0;</dd> 
<dt>•</dt> 
<dd>Intel VMD for NVMe SSDs - in case of strange behavior of the <b>pcilmr,</b> try to run it with the VMD turned off.</dd>
</dl>
<p><b>Device (link) requirements:</b></p>
<dl> 
 
<dd><i>Configured by the user before running the utility, the utility does not change them:</i></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The current Link data rate must be 16.0 GT/s or higher (right now utility supports 16 GT/s and 32 GT/s Links);</dd> 
<dt>•</dt> 
<dd>Link Downstream Component must be at D0 Power Management State.</dd>
<dd><i>Configured by the utility during operation, utility set them to their original </i> <i>state after receiving the results:</i></dd></dl> <dl> 
<dt>•</dt> 
<dd>The ASPM must be disabled in both the Downstream Port and Upstream Port;</dd> 
<dt>•</dt> 
<dd>The Hardware Autonomous Speed Disable bit of the Link Control 2 register must be Set in both the Downstream Port and Upstream Port;</dd> 
<dt>•</dt> 
<dd>The Hardware Autonomous Width Disable bit of the Link Control register must be Set in both the Downstream Port and Upstream Port.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>pcilmr</b> utility allows you to take advantage of the PCIe Lane Margining at the Receiver capability which is mandatory for all Ports supporting a data rate of 16.0 GT/s or higher, including Pseudo Ports (Retimers). Lane Margining at Receiver enables system software to obtain the margin information of a given Receiver while the Link is in the L0 state. The margin information includes both voltage and time, in either direction from the current Receiver position. Margining support for timing is required, while support for voltage is optional at 16.0 GT/s and required at 32.0 GT/s and higher data rates. Also, independent time margining and independent voltage margining is optional.</p>
<p>Utility to get an approximation of the eye margin diagram in the form of a rhombus (by four points). Lane Margining at the Receiver capability enables users to margin PCIe links without a hardware debugger and without the need to stop the target system. Utility can be useful to debug link issues due to receiver margins.</p>
<p><b>pcilmr</b> requires root privileges (to access Extended Configuration Space), but during our testing there were no problems with the devices and they successfully returned to their normal initial state after the end of testing.</p>
 <h2>RESULTS GRADING</h2>
<p>The PCIe specification provides reference values for the eye diagram, which are also used by the <b>pcilmr</b> to evaluate the results, but it seems that it makes sense to contact the manufacturer of a particular device for references.</p>
<p>The utility uses values set in PCIe Base Spec Rev. 5.0 Section 8.4.2 as the default eye width and height minimum references. Recommended values were taken from the PCIe Architecture PHY Test Spec Rev 5.0 (Transmitter Electrical Compliance).</p>
<p>Reference grading values currently used by the utility are presented in the table below:</p>

<table style="border-style: solid;"> <tr> <td style="text-align: center; border-right-style: solid;"></td> <td colspan="2" style="text-align: center; border-right-style: solid;"><b>16 GT/s (Gen 4)</b></td> <td colspan="2" style="text-align: center;"><b>32 GT/s (Gen 5)</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"><b>EW</b></td> <td style="text-align: center; border-right-style: solid;"><b>EH</b></td> <td style="text-align: center; border-right-style: solid;"><b>EW</b></td> <td style="text-align: center;"><b>EH</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Min</b></td> <td style="text-align: center; border-right-style: solid;">18.75 ps 30% UI</td> <td style="text-align: center; border-right-style: solid;">15 mV</td> <td style="text-align: center; border-right-style: solid;">9.375 ps 30% UI</td> <td style="text-align: center;">15 mV</td> </tr> <tr> <td style="border-right-style: solid;"><b>Rec</b></td> <td style="text-align: center; border-right-style: solid;">23.75 ps 38% UI</td> <td style="text-align: center; border-right-style: solid;">21 mV</td> <td style="text-align: center; border-right-style: solid;">10.157 ps 33% UI</td> <td style="text-align: center;">19.75 mV</td> </tr>
</table>
<p><b>pcilmr</b> uses full eye width and height values to grade lanes. However, it is possible that device supports only one side margining. In such cases by default utility will calculate EW or EH as a double one side result.</p>
<p>If info for specific device is available, you can configure grading criteria and tweak utility behavior in one-side only cases for your device using <i>-g</i> link specific option (see below).</p>
 <h2>HARDWARE QUIRKS SUPPORT</h2>
<p>Thanks to testing or directly from the manufacturer's documentation, we know that some devices require special treatment during the margining. Utility detects such devices based on their Vendor ID - Device ID pair. Right now the list of special devices is hardcoded in <i>margin_hw</i> file. For such devices utility can automatically adjust port margining parameters or grading options.</p>
<p>For example, for Ice Lake CPUs RC ports <b>pcilmr</b> will change device MaxVoltageOffset value and will force the use of '<i>one side is the whole</i>' grading mode.</p>
 <h2>OPTIONS</h2> <h3>Device Specifier</h3>
<p><b>You can specify Downstream or Upstream Port of the Link.</b></p>
<dl> 
<dt><b>&lt;device/component&gt; 	</b></dt> 
<dd>[<i>&lt;domain&gt;</i>:]<i>&lt;bus&gt;</i>:<i>&lt;dev&gt;</i>.<i>&lt;func&gt;</i> (see <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8))</dd>
</dl> <h3>Utility Modes</h3>
<dl> 
<dt><b>--margin</b><i> &lt;downstream component&gt; ...</i></dt> 
<dd>Margin selected Links.</dd> 
<dt><b>--full</b></dt> 
<dd>Margin all ready for testing (in a meaning similar to the <b>--scan</b> option) Links in the system (one by one).</dd> 
<dt><b>--scan</b></dt> 
<dd>Scan for Links with negotiated speed 16 GT/s or higher. Mark &quot;Ready&quot; those of them in which at least one of the Link sides have Margining Ready bit set meaning that these Links are ready for testing and you can run utility on them.</dd>
</dl> <h3>Margining Common (for all specified links) options</h3>
<p><b>-c</b> Print Device Lane Margining Capabilities only. Do not run margining.</p>
<dl> 
<dt><b>-e</b><i> &lt;errors&gt;</i></dt> 
<dd>Specify Error Count Limit for margining. <br/> Default: 4.</dd> 
<dt><b>-o</b><i> &lt;directory&gt;</i></dt> 
<dd>Save margining results in csv form into the specified directory. Utility will generate file with the name in form of &quot;lmr_<i>&lt;port&gt;</i>_Rx<i>#</i>_<i>&lt;timestamp&gt;</i>.csv&quot; for each successfully tested receiver.</dd> 
<dt><b>-d</b><i> &lt;time&gt;</i></dt> 
<dd>Specify dwell time in seconds for the margining step. <br/> Default: 1 s</dd>
</dl> <h3>Margining Link specific options</h3>
<dl> 
<dt><b>-l</b><i> &lt;lane&gt;</i><b>[</b><i>,&lt;lane&gt;...</i><b>]</b></dt> 
<dd>Specify lanes for margining. <br/> Remember that Device may use Lane Reversal for Lane numbering. However, utility uses logical lane numbers in arguments and for logging. Utility will automatically determine Lane Reversal and tune its calls. <br/> Default: all link lanes.</dd> 
<dt><b>-r</b><i> &lt;recvn&gt;</i><b>[</b><i>,&lt;recvn&gt;...</i><b>]</b></dt> 
<dd>Specify Receivers to select margining targets. <br/> Default: all available Receivers (including Retimers).</dd> 
<dt><b>-p</b><i> &lt;parallel_lanes&gt;</i></dt> 
<dd>Specify number of lanes to margin simultaneously. <br/> According to spec it's possible for Receiver to margin up to MaxLanes + 1 lanes simultaneously, but during testing, performing margining on several lanes simultaneously led to results that were different from sequential margining, so this feature requires additional verification and <i>-p</i> option right now is for experiments mostly. <br/> Default: 1.</dd>
</dl>
<p><b>Use only one of -T/-t options at the same time (same for -V/-v).</b> <br/> <b>Without these options utility will use MaxSteps from Device</b> <b>capabilities as test limit.</b></p>
<dl> 
<dt><b>-T</b></dt> 
<dd>Time Margining will continue until the Error Count is no more than an Error Count Limit. Use this option to find Link limit.</dd> 
<dt><b>-t</b><i> &lt;steps&gt;</i></dt> 
<dd>Specify maximum number of steps for Time Margining.</dd> 
<dt><b>-V</b></dt> 
<dd>Same as <i>-T</i> option, but for Voltage.</dd> 
<dt><b>-v</b><i> &lt;steps&gt;</i></dt> 
<dd>Specify maximum number of steps for Voltage Margining.</dd> 
<dt><b>-g</b><i> &lt;recvn&gt;</i><b>t=</b><i>&lt;criteria&gt;</i><b>{%|ps}[,f]</b></dt> 
 
<dt><i> &lt;recvn&gt;</i><b>t=f[,</b><i>&lt;criteria&gt;</i><b>{%|ps}]</b></dt> 
 
<dt><i> &lt;recvn&gt;</i><b>v=</b><i>&lt;criteria&gt;</i><b>[,f]</b></dt> 
 
<dt><i> &lt;recvn&gt;</i><b>v=f[,</b><i>&lt;criteria&gt;</i><b>]</b></dt> 
<dd>Specify pass/fail grading criteria for eye width (timing - t) or height (voltage - v) for one of the link receivers. For EW you must choose one of the units (% UI or ps), for EH mV is used. <br/> Additional flag <i>f</i> is for situations when port doesn't support two side independent margining. In such cases by default utility will calculate EW or EH as a double one side result. You can add <i>f</i> flag for <i>-g</i> option to tell the utility that the result in one direction is actually the measurement of the full eye and it does not need to be multiplied. This is so called '<i>one side is the whole</i>' grading mode.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Utility syntax example:</p>
<p><b>pcilmr -o </b><i>csv ab:0.0 </i><b>-r </b><i>1,6 </i><b>-g </b><i>1t=20% </i><b>-g </b><i>1v=f,30 52:0.0 </i><b>-l </b><i>0,1,2 </i><b>-TV</b></p>
<p><a href="https://gist.github.com/bombanya/f2b15263712757ffba1a11eea011c419">Examples of collected results on different systems.</a></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b>PCI Express Base Specification (Lane Margining at Receiver)</b></p>
