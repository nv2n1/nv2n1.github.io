---
title: "Test2::EventFacet::Error(3)"
name: "test2-eventfacet-error"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-error/"
description: "Test2::EventFacet::Error – Facet for errors that need to be shown."
---

<p>Test2::EventFacet::Error – Facet for errors that need to be shown.</p> <h2>DESCRIPTION</h2>
<p>This facet is used when an event needs to convey errors.</p> <h2>NOTES</h2>
<p>This facet has the hash key 'errors', and is a list of facets instead of a single item.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $error-&gt;{details}</dt> 
 
<dt>$string = $error-&gt;<b>details()</b></dt> 
<dd>Explanation of the error, or the error itself (such as an exception). In perl exceptions may be blessed objects, so this field may contain a blessed object.</dd> 
<dt>$short_string = $error-&gt;{tag}</dt> 
 
<dt>$short_string = $error-&gt;<b>tag()</b></dt> 
<dd>Short tag to categorize the error. This is usually 10 characters or less, formatters may truncate longer tags.</dd> 
<dt>$bool = $error-&gt;{fail}</dt> 
 
<dt>$bool = $error-&gt;<b>fail()</b></dt> 
<dd>Not all errors are fatal, some are displayed having already been handled. Set this to true if you want the error to cause the test to fail. Without this the error is simply a diagnostics message that has no effect on the overall pass/fail result.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
