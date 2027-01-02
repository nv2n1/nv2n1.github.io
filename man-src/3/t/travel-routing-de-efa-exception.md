---
title: "Travel::Routing::DE::EFA::Exception(3)"
name: "travel-routing-de-efa-exception"
section: "3"
letter: "t"
url: "/docs/linux/man/3-travel-routing-de-efa-exception/"
description: "Travel::Routing::DE::EFA::Exception – Travel::Routing::DE::EFA Exceptions"
---

<p>Travel::Routing::DE::EFA::Exception – Travel::Routing::DE::EFA Exceptions</p> <h2>DESCRIPTION</h2>
<p>All Exceptions thrown by Travel::Routing::DE::EFA are Travel::Routing::DE::EFA::Exception objects created by <b>Exception::Class</b>(3pm).</p>
<p>See <b>Exception::Class::Base</b>(3pm) for their common methods.</p> <h2>LIST OF EXCEPTIONS</h2> <h3>Travel::Routing::DE::EFA::Exception::Setup</h3>
<p>An argument to <b>new</b> had an invalid format.</p>
<p>Additional methods:</p>
<dl> 
<dt>$exception-&gt;option</dt> 
<dd>The option in which the error occurred.</dd> 
<dt>$exception-&gt;have</dt> 
<dd>The argument we got.</dd> 
<dt>$exception-&gt;want</dt> 
<dd>What kind of argument we want.</dd>
</dl> <h3>Travel::Routing::DE::EFA::Exception::Net</h3>
<p>The HTTP request to the efa interface failed. Contains an <b>HTTP::Response</b>(3pm) object describing the error in <b>http_response</b>.</p> <h3>Travel::Routing::DE::EFA::Exception::NoData</h3>
<p>We got no parsable data from the EFA service</p> <h3>Travel::Routing::DE::EFA::Exception::Ambiguous</h3>
<p>Our request contained ambiguous data. <b>post_key</b> contains the relevant POST key and <b>post_value</b> the corresponding input value. <b>possibilities</b> is a pipe-separated string of acceptable values reported by the EFA service.</p> <h3>Travel::Routing::DE::EFA::Exception::NoConnections</h3>
<p>The EFA service found no connections for our request.</p> <h2>SEE ALSO</h2>
<p><b>Travel::Routing::DE::EFA</b>(3pm)</p>
