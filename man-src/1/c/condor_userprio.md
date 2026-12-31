---

title: "condor_userprio(1)"
name: "condor_userprio"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_userprio/"
description: "condor_userprio – HTCondor Manual"
---

<p>condor_userprio – HTCondor Manual</p>
<p>Manage submitter priorities.</p>

 <h2>SYNOPSIS</h2>
<p>condor_userprio [-help]</p><p>condor_userprio [-name negotiatorname] [-inputfile filename] [-pool hostname[:port]] [Edit Option | Display Options [submitter]]</p><h2>DESCRIPTION</h2>
<p>Modify or display priority information for submitters and/or groups from HTCondor's accounting. By default, only display active submitters (i.e. submitters whose usage was recorded in the last 24 hours).</p>
<p><b>Note:</b></p> <p>For the purposes of accounting and fair share, HTCondor &quot;charges&quot; usage to a submitter. A submitter, by default, is the same as the operating system user. This means one user of HTCondor, such as <b>Taylor</b>, may have multiple submitter accounts on different Access Points i.e. <b>taylor@ap1.chtc.wisc.edu</b> and <b>taylor@ap2.chtc.wisc.edu</b>.</p><h2>OPTIONS</h2> <h3>General</h3> <dl> 
<dt><b>-debug[:level]</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;. Optional debug <i>level</i>s can be specified.</dd> 
<dt><b>-help</b></dt> 
<dd>Display tool usage information.</dd> 
<dt><b>-inputfile</b> <i>filename</i></dt> 
<dd>Read priority information from <i>filename</i>.</dd> 
<dt><b>-name</b> <i>negotiatorname</i></dt> 
<dd>Send the command to a machine identified by <i>negotiatorname</i>.</dd> 
<dt><b>-pool</b> <i>hostname[:port]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number.</dd>
</dl>
<h3>Edit Options</h3> <dl> 
<dt><b>-delete</b> <i>submitter</i></dt> 
<dd>Remove the specified <i>submitter</i> from HTCondor's accounting.</dd> 
<dt><b>-resetall</b></dt> 
<dd>Reset the accumulated usage of all the submitters to zero.</dd> 
<dt><b>-resetusage</b> <i>submitter</i></dt> 
<dd>Reset the accumulated usage of the submitter specified by <i>submitter</i> to zero.</dd> 
<dt><b>-setaccum</b> <i>submitter</i> <i>value</i></dt> 
<dd>Set the accumulated usage of the submitter specified by <i>submitter</i> to the specified floating point <i>value</i>.</dd> 
<dt><b>-setbegin</b> <i>submitter</i> <i>value</i></dt> 
<dd>Set the begin usage time of the submitter specified by <i>submitter</i> to the specified <i>value</i>.</dd> 
<dt><b>-setlast</b> <i>submitter</i> <i>value</i></dt> 
<dd>Set the last usage time of the submitter specified by <i>submitter</i> to the specified <i>value</i>.</dd> 
<dt><b>-setfactor</b> <i>submitter</i> <i>value</i></dt> 
<dd>Set the priority factor of the submitter specified by <i>submitter</i> to the specified <i>value</i>. When combined with <b>-duration</b>, the priority factor is set as a temporary <i>lease</i>: at the next negotiation cycle on or after <i>seconds</i> have elapsed, the priority factor is automatically restored to its prior value. Lease state is persistent across a <i>condor_negotiator</i> restart. It is an error to set a lease while one is already in effect for the same submitter; cancel the existing lease first with <b>-cancelfactorlease</b>.</dd> 
<dt><b>-setprio</b> <i>submitter</i> <i>value</i></dt> 
<dd>Set the real priority of the submitter specified by <i>submitter</i> to the specified <i>value</i>.</dd> 
<dt><b>-setceiling</b> <i>submitter</i> <i>value</i></dt> 
<dd>Set the ceiling for the submitter specified by <i>submitter</i> to the specified <i>value</i>. Where <i>value</i> is the sum of the SlotWeight of all running jobs (See SLOT_WEIGHT &lt;href=&quot;../admin-manual/configuration/startd.html#SLOT_WEIGHT&quot;&gt;). Setting the ceiling to -1 clears any previously set ceiling, and sets the effective ceiling to unlimited. When combined with <b>-duration</b>, the ceiling is set as a temporary <i>lease</i>: at the next negotiation cycle on or after <i>seconds</i> have elapsed, the ceiling is automatically restored to its prior value. Lease state is persistent, so it survives a <i>condor_negotiator</i> restart. It is an error to set a lease while one is already in effect for the same submitter; cancel the existing lease first with <b>-cancelceilinglease</b>.</dd> 
<dt><b>-duration</b> <i>seconds</i></dt> 
<dd>Only valid with <b>-setceiling</b>, <b>-setfloor</b>, or <b>-setfactor</b>. Make the corresponding value a lease that expires after <i>seconds</i> seconds, at which point the prior value is restored.</dd> 
<dt><b>-cancelceilinglease</b> <i>submitter</i></dt> 
<dd>Cancel an in-effect ceiling lease for <i>submitter</i>, immediately restoring the ceiling value that was in effect before the lease was set. It is an error if no lease is in effect.</dd> 
<dt><b>-cancelfloorlease</b> <i>submitter</i></dt> 
<dd>Cancel an in-effect floor lease for <i>submitter</i>, immediately restoring the floor value that was in effect before the lease was set. It is an error if no lease is in effect.</dd> 
<dt><b>-cancelfactorlease</b> <i>submitter</i></dt> 
<dd>Cancel an in-effect priority-factor lease for <i>submitter</i>, immediately restoring the priority factor that was in effect before the lease was set. It is an error if no lease is in effect.</dd> 
<dt><b>-setfloor</b> <i>submitter</i> <i>value</i></dt> 
<dd>Set the floor for the submitter specified by <i>submitter</i> to the specified <i>value</i>. Where <i>value</i> is the sum of the SlotWeight of all running jobs (See SLOT_WEIGHT &lt;href=&quot;../admin-manual/configuration/startd.html#SLOT_WEIGHT&quot;&gt;). Setting the floor to 0 clears any previously set floor. When combined with <b>-duration</b>, the floor is set as a temporary <i>lease</i>: at the next negotiation cycle on or after <i>seconds</i> have elapsed, the floor is automatically restored to its prior value. Lease state is persistent across a <i>condor_negotiator</i> restart. It is an error to set a lease while one is already in effect for the same submitter; cancel the existing lease first with <b>-cancelfloorlease</b>.</dd>
</dl>
<h3>Display Options</h3> <dl> 
<dt><b>-activefrom</b> <i>month</i> <i>day</i> <i>year</i></dt> 
<dd>Display information for submitters who have some recorded accumulated usage since the specified date.</dd> 
<dt><b>-all</b></dt> 
<dd>Display all available fields about each group or submitters (active).</dd> 
<dt><b>-allusers</b></dt> 
<dd>Display information for all the submitters (active and inactive) who have some recorded accumulated usage.</dd> 
<dt><b>-collector</b></dt> 
<dd>Force the query to come from the collector.</dd> 
<dt><b>-negotiator</b></dt> 
<dd>Force the query to come from the negotiator instead of the collector.</dd> 
<dt><b>-af/-autoformat[:jlhVr,tng]</b> <i>Attribute [Attribute ...]</i></dt> 
<dd>Display attribute(s) or expression(s) formatted in a default way depending on the type of each <i>Attribute</i> specified after the option. It is assumed that no <i>Attribute</i>s begin with a dash character so that the next word that begins with a dash is considered another option. This option may be followed by a colon character and formatting qualifiers to deviate the output formatting from the default:</dd>
</dl> <ul> <li><b>j</b> print the ClassAds associated JobID as the first field.</li> <li><b>l</b> label each field.</li> <li><b>h</b> print column headings before the first line of output.</li> <li><b>V</b> use <b>%V</b> rather than <b>%v</b> for formatting (string values are quoted).</li> <li><b>r</b> print &quot;raw&quot;, or unevaluated values.</li> <li><b>,</b> add a comma character after each field.</li> <li><b>t</b> add a tab character before each field instead of the default space character.</li> <li><b>n</b> add a newline character after each field.</li> <li><b>g</b> add a newline character between ClassAds, and suppress spaces before each field.</li>
</ul>
<p><b>Warning:</b></p> <p>The <b>n</b> and <b>,</b> qualifiers may not be used together.</p><p>The <b>l</b> and <b>h</b> qualifiers may not be used together.</p>
<dl> 
<dt><b>-constraint</b> <i>expr</i></dt> 
<dd>Display submitters and groups that satisfy the expression.</dd> 
<dt><b>-flat</b></dt> 
<dd>Display information such that submitters within hierarchical groups are not listed with their group.</dd> 
<dt><b>-groupid</b></dt> 
<dd>Display group ID.</dd> 
<dt><b>-getreslist</b> <i>submitter</i></dt> 
<dd>Display all the resources currently allocated to the submitter specified by <i>submitter</i>.</dd> 
<dt><b>-grouporder</b></dt> 
<dd>Display submitter information with accounting group entries at the top of the list, and in breadth-first order within the group hierarchy tree.</dd> 
<dt><b>-grouprollup</b></dt> 
<dd>For hierarchical groups, the display shows sums as computed for groups, and these sums include sub groups.</dd> 
<dt><b>-hierarchical</b></dt> 
<dd>Display information such that submitters within hierarchical groups are listed with their group.</dd> 
<dt><b>-legacy</b></dt> 
<dd>For use with the <b>-long</b> option, displays attribute names and values as a single ClassAd.</dd> 
<dt><b>-long</b></dt> 
<dd>Display ClassAds in long format.</dd> 
<dt><b>-modular</b></dt> 
<dd>Modifies the display when using the <b>-long</b> option, such that attribute names and values are shown as distinct ClassAds.</dd> 
<dt><b>-order</b></dt> 
<dd>Display group order.</dd> 
<dt><b>-priority</b></dt> 
<dd>Display fields with submitter priority information.</dd> 
<dt><b>-most</b></dt> 
<dd>Display fields considered to be the most useful. This is the default set of fields displayed.</dd> 
<dt><b>-quotas</b></dt> 
<dd>Display fields relevant to hierarchical group quotas.</dd> 
<dt><b>-sortkey</b></dt> 
<dd>Display group sort key.</dd> 
<dt><b>-surplus</b></dt> 
<dd>Display usage surplus.</dd> 
<dt><b>-usage</b></dt> 
<dd>Display usage information for each group or submitter.</dd> 
<dt><b><i>submitter</i></b></dt> 
<dd>Display information only for the specified submitter.</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>The default tool output will display the following information for each active submitter</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Effective Priority</td> <td>The effective priority value of the submitter, which is used to calculate the submitter's share when allocating resources. A lower value means a higher priority, and the minimum value (highest priority) is 0.5. The effective priority is calculated by multiplying the real priority by the priority factor.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Priority Factor</td> <td>The system administrator can set this value for each submitter, thus controlling a submitter's effective priority relative to other submitters. This can be used to create different classes of submitters.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Weighted In Use</td> <td>The number of resources currently used.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Total Usage (Weighted hours)</td> <td>The accumulated number of resource-hours used by the submitter since the usage start time.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Time Since Last Usage</td> <td>Elapsed time since the specific submitter last had claimed resources.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Submitter Floor</td> <td>The minimum guaranteed number of CPU cores assigned to the specific submitter.</td> </tr> <tr> <td style="border-right-style: solid;">Submitter Ceiling</td> <td>Maximum number of CPU cores assigned to the specific submitter.</td> </tr>
</table>
<p>When executed with the <b>-all</b> option, the following additional columns of information will be displayed</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Field</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Real Priority</td> <td>The value of the real priority of the submitter. This value follows the submitter's resource usage.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Usage Start Time</td> <td>The time since when usage has been recorded for the submitter. This time is set when a submitter job runs for the first time. It is reset to the present time when the usage for the submitter is reset.</td> </tr> <tr> <td style="border-right-style: solid;">Last Usage Time</td> <td>The most recent time a resource usage has been recorded for the submitter.</td> </tr>
</table>
<p>For security purposes of authentication and authorization, specifying an Edit Option requires the ADMINISTRATOR level of access.</p> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p> <h2>EXAMPLES</h2>
<p>Display default information about active submitters</p> 
<pre>$ condor_userprio
</pre>
<p>Display all information about active submitters</p> 
<pre>$ condor_userprio -all
</pre>
<p>Display default information for active submitters Bill and Ted associated with Access Point <b>excellent.host.machine</b></p> 
<pre>$ condor_userprio bill@excellent.host.machine ted@excellent.host.machine
</pre>
<p>Display default information for every submitter</p> 
<pre>$ condor_userprio -allusers
</pre>
<p>Display usage information for all active submitters</p> 
<pre>$ condor_userprio -usage
</pre>
<p>Remove submitter <b>taylor@ap2.chtc.wisc.edu</b> from HTCondor's accounting</p> 
<pre>$ condor_userprio -delete taylor@ap2.chtc.wisc.edu
</pre>
<p>Reset accumulated usages for all submitters to zero</p> 
<pre>$ condor_userprio -resetall
</pre>
<p>Reset accumulated usage for submitter <b>jfk@white.house.gov</b> to zero</p> 
<pre>$ condor_userprio -resetusage jfk@white.house.gov
</pre>
<p>Set submitter <b>frodo@mount.doom.mordor</b> accumulated usage to <b>6.0</b></p> 
<pre>$ condor_userprio -setaccum frodo@mount.doom.mordor 6.0
</pre>
<p>Set submitter <b>taylor@ap1.cthc.wisc.edu</b> priority to <b>100</b></p> 
<pre>$ condor_userprio -setprio taylor@ap1.cthc.wisc.edu 100
</pre>
<p>Set submitter <b>taylor@ap1.cthc.wisc.edu</b> usage ceiling to <b>50</b></p> 
<pre>$ condor_userprio -setceiling taylor@ap1.cthc.wisc.edu 50
</pre>
<p>Set submitter <b>taylor@ap1.cthc.wisc.edu</b> usage floor floor to <b>5</b></p> 
<pre>$ condor_userprio -setfloor taylor@ap1.cthc.wisc.edu 5
</pre>
<h2>SEE ALSO</h2>
<p>None.</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
