---
title: "backup_setexp(8)"
name: "backup_setexp"
section: "8"
letter: "b"
url: "/docs/linux/man/8-backup_setexp/"
description: "backup_setexp – Sets the expiration date for existing dump levels."
---

<p>backup_setexp – Sets the expiration date for existing dump levels.</p> <h2>SYNOPSIS</h2>
<p>backup setexp -dump &lt;dump level name&gt;+ [-expires &lt;expiration date&gt;+] [-localauth] [-cell &lt;cell name&gt;] [-help]</p><p>backup se -d &lt;dump level name&gt;+ [-e &lt;expiration date&gt;+] [-l] [-c &lt;cell name&gt;] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>backup setexp</b> command sets or changes the expiration date associated with each specified dump level, which must already exist in the dump hierarchy.</p>
<p>Use the <b>-expires</b> argument to associate an expiration date with each dump level. When the Backup System subsequently creates a dump at the dump level, it uses the specified value to derive the dump's expiration date, which it records on the label of the tape (or backup data file). The Backup System refuses to overwrite a tape until after the latest expiration date of any dump that the tape contains, unless the <b>backup</b> <b>labeltape</b> command is used to relabel the tape. If a dump level does not have an expiration date, the Backup System treats dumps created at the level as expired as soon as it creates them.</p>
<p>(Note that the Backup System does not automatically remove a dump's record from the Backup Database when the dump reaches its expiration date, but only if the tape that contains the dump is recycled or relabeled. To remove expired and other obsolete dump records, use the <b>backup</b> <b>deletedump</b> command.)</p>
<p>Define either an absolute or relative expiration date:</p>
<ul> <li>An absolute expiration date defines the month/day/year (and, optionally, hour and minutes) at which a dump expires. If the expiration date predates the dump creation time, the Backup System immediately treats the dump as expired.</li> <li>A relative date defines the number of years, months, or days (or a combination of the three) after the dump's creation that it expires. When the Backup System creates a dump at the dump level, it calculates an actual expiration date by adding the relative date to the start time of the dump operation.</li>
</ul>
<p>If the command is used to change an existing expiration date associated with a dump level, the new date applies only to dumps created after the change. Existing dumps retain the expiration date assigned at the time they were created.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-dump</b> &lt;<i>dump level name</i>&gt;+</dt> 
<dd>Specifies the full pathname of each dump level to assign the expiration date specified by the <b>-expires</b> argument.</dd> 
<dt><b>-expires</b> &lt;<i>expiration date</i>&gt;+</dt> 
<dd>Defines the absolute or relative expiration date to associate with each dump level named by the <b>-dump</b> argument. Absolute expiration dates have the following format:  <pre>   [at] {NEVER | &lt;mm&gt;/&lt;dd&gt;/&lt;yyyy&gt; [&lt;hh&gt;:&lt;MM&gt;] }
    </pre> <p>where the optional word at is followed either by the string &quot;NEVER&quot;, which indicates that dumps created at the dump level never expire, or by a date value with a required portion (&lt;mm&gt; for month, &lt;dd&gt; for day, and &lt;yyyy&gt; for year) and an optional portion (&lt;hh&gt; for hours and &lt;MM&gt; for minutes).</p> <p>Omit the &lt;hh&gt;:&lt;MM&gt; portion to use the default of midnight (00:00 hours), or provide a value in 24-hour format (for example, &quot;20:30&quot; is 8:30 p.m.). Valid values for the year range from 1970 to 2037; higher values are not valid because the latest possible date in the standard UNIX representation is in February 2038. The command interpreter automatically reduces later dates to the maximum value.</p> <p>Relative expiration dates have the following format:</p>  <pre>   [in] [&lt;years&gt;y] [&lt;months&gt;m] [&lt;days&gt;d]
    </pre> <p>where the optional word in is followed by at least one of a number of years (maximum 9999) followed by the letter &quot;y&quot;, a number of months (maximum 12) followed by the letter &quot;m&quot;, or a number of days (maximum 31) followed by the letter &quot;d&quot;. If providing more than one of the three, list them in the indicated order. If the date that results from adding the relative expiration value to a dump's creation time is later than the latest possible date in the UNIX time representation, the Backup System automatically reduces it to that date.</p> </dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. The <b>backup</b> command interpreter presents it to the Backup Server, Volume Server and VL Server during mutual authentication. Do not combine this flag with the <b>-cell</b> argument. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. Do not combine this argument with the <b>-localauth</b> flag. For more details, see <b>backup</b>(8).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example associates an absolute expiration date of 10:00 p.m. on 31 December 1999 with the dump level &quot;/1998/december&quot;:</p>

<pre>   % backup setexp -dump /1998/december -expires at 12/31/1999 22:00
</pre>
<p>The following example associates a relative expiration date of 7 days with the two dump levels &quot;/monthly/week1&quot; and &quot;/monthly/week2&quot;:</p>

<pre>   % backup setexp -dump /monthly/week1 /monthly/week -expires 7d
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be listed in the <i>/etc/openafs/server/UserList</i> file on every machine where the Backup Server is running, or must be logged onto a server machine as the local superuser &quot;root&quot; if the <b>-localauth</b> flag is included.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>backup_adddump</b>(8), <b>backup_deldump</b>(8), <b>backup_listdumps</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
