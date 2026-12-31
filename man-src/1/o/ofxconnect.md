---

title: "ofxconnect(1)"
name: "ofxconnect"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ofxconnect/"
description: "libofx – Create a statement request file"
---

<p>libofx – Create a statement request file</p> <h2>SYNOPSIS</h2>
<pre><code>ofxconnect [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>prints to stdout the created OFX file based on the options you pass it. currently it will only create a statement request file. you can POST this to an OFX server to request a statement from that financial institution for that account.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>--fipid</b>=<i>STRING</i></dt> 
<dd>FI partner identifier (looks up fid, org &amp; url from partner server)</dd> 
<dt><b>--fid</b>=<i>STRING</i></dt> 
<dd>FI identifier</dd> 
<dt><b>--org</b>=<i>STRING</i></dt> 
<dd>FI org tag</dd> 
<dt><b>--bank</b>=<i>STRING</i></dt> 
<dd>IBAN bank identifier</dd> 
<dt><b>--broker</b>=<i>STRING</i></dt> 
<dd>Broker identifier</dd> 
<dt><b>--user</b>=<i>STRING</i></dt> 
<dd>User name</dd> 
<dt><b>--pass</b>=<i>STRING</i></dt> 
<dd>Password</dd> 
<dt><b>--acct</b>=<i>STRING</i></dt> 
<dd>Account ID</dd> 
<dt><b>--type</b>=<i>INT</i></dt> 
<dd>Account Type 1=checking 2=invest 3=ccard</dd> 
<dt><b>--past</b>=<i>LONG</i></dt> 
<dd>How far back to look from today (in days)</dd> 
<dt><b>--url</b>=<i>STRING</i></dt> 
<dd>Url to POST the data to (otherwise goes to stdout)</dd> 
<dt><b>--trid</b>=<i>INT</i></dt> 
<dd>Transaction id</dd>
<dd>Group: command</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--statement-req</b></dt> 
<dd>Request for a statement</dd> 
<dt><b>-a</b>, <b>--accountinfo-req</b></dt> 
<dd>Request for a list of accounts</dd> 
<dt><b>-p</b>, <b>--payment-req</b></dt> 
<dd>Request to make a payment</dd> 
<dt><b>-i</b>, <b>--paymentinquiry-req</b></dt> 
<dd>Request to inquire about the status of a payment</dd> 
<dt><b>-b</b>, <b>--bank-list</b></dt> 
<dd>List all known banks</dd> 
<dt><b>-f</b>, <b>--bank-fipid</b></dt> 
<dd>List all fipids for a given bank</dd> 
<dt><b>-v</b>, <b>--bank-services</b></dt> 
<dd>List supported services for a given fipid</dd> 
<dt><b>--allsupport</b></dt> 
<dd>List all banks which support online banking</dd>
</dl>
