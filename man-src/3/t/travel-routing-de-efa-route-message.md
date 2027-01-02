---
title: "Travel::Routing::DE::EFA::Route::Message(3)"
name: "travel-routing-de-efa-route-message"
section: "3"
letter: "t"
url: "/docs/linux/man/3-travel-routing-de-efa-route-message/"
description: "Travel::Routing::DE::EFA::Route::Message – contains a message related to a route or route part."
---

<p>Travel::Routing::DE::EFA::Route::Message – contains a message related to a route or route part.</p> <h2>SYNOPSIS</h2>
<pre><code>    for my $m ($routepart-&gt;regular_notes, $routepart-&gt;current_notes) {
        if ($m-&gt;is_detailed) {
            printf("%s: %s\n", $m-&gt;subtitle, $m-&gt;subject);
        }
        else {
            say $m-&gt;summary;
        }
    }</code></pre><h2>VERSION</h2>
<p>version 2.24</p> <h2>DESCRIPTION</h2>
<p><b>Travel::Routing::DE::EFA::Route::Message</b> contains information about a specific route or route part, such as wheelchair accessibility, unscheduled route diversions and cancelled stops. Often, this information is not used in the backend's route calculation, so a message may invalidate a certain route or route part.</p>
<p>There are two types of messages provided by the backend: oneliners and detailed messages. There is no known distinction regarding their type or content. Also, there are some other backend-provided fields not yet covered by this module, so expect changes in future releases.</p>
<p>A oneline message consists of a single string which can be accesed using <b>subject</b> or <b>summary</b> and its <b>is_detailed</b> accessor returns false.</p>
<p>A detailed message has a subject, subtitle, summary and detailed HTML content.</p> <h2>METHODS</h2> <h3>ACCESSORS</h3>
<dl> 
<dt>$message-&gt;is_detailed</dt> 
<dd>True if all accessors (fields) are set, false otherwise. When this field is false, only <b>summary</b> and <b>subject</b> are set (and they will return the same string).</dd> 
<dt>$message-&gt;summary</dt> 
<dd>Message summary.</dd> 
<dt>$message-&gt;subject</dt> 
<dd>Message subject. May be the same string as the subtitle.</dd> 
<dt>$message-&gt;subtitle</dt> 
<dd>Message subtitle. May be the same string as the summary.</dd> 
<dt>$message-&gt;raw_content</dt> 
<dd>Raw HTML content. May contain information not available via any other accessor.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>DEPENDENCIES</h2>
<p>None.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>This module does not yet provide access to all data provided by the backend. Most notably, <b>raw_content</b> is not properly parsed yet.</p> <h2>SEE ALSO</h2>
<p><b>Travel::Routing::DE::EFA</b>(3pm), <b>Travel::Routing::DE::EFA::Route::Part</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2015 by Birte Kristina Friesel &lt;derf@finalrewind.org&gt;</p> <h2>LICENSE</h2>
<p>This program is licensed under the same terms as Perl itself.</p>
