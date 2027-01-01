---
title: "Template::Constants(3)"
name: "template-constants"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-constants/"
description: "Template::Constants – Defines constants for the Template Toolkit"
---

<p>Template::Constants – Defines constants for the Template Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Constants qw( :status :error :all );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Constants&quot; modules defines, and optionally exports into the caller's namespace, a number of constants used by the Template package.</p>
<p>Constants may be used by specifying the &quot;Template::Constants&quot; package explicitly:</p>

<pre>    use Template::Constants;
    print Template::Constants::STATUS_DECLINED;
</pre>
<p>Constants may be imported into the caller's namespace by naming them as options to the &quot;use Template::Constants&quot; statement:</p>

<pre>    use Template::Constants qw( STATUS_DECLINED );
    print STATUS_DECLINED;
</pre>
<p>Alternatively, one of the following tagset identifiers may be specified to import sets of constants: '&quot;:status&quot;', '&quot;:error&quot;', '&quot;:all&quot;'.</p>

<pre>    use Template::Constants qw( :status );
    print STATUS_DECLINED;
</pre>
<p>Consult the documentation for the &quot;Exporter&quot; module for more information on exporting variables.</p> <h2>EXPORTABLE TAG SETS</h2>
<p>The following tag sets and associated constants are defined:</p>

<pre>    :status
        STATUS_OK             # no problem, continue
        STATUS_RETURN         # ended current block then continue (ok)
        STATUS_STOP           # controlled stop (ok)
        STATUS_DONE           # iterator is all done (ok)
        STATUS_DECLINED       # provider declined to service request (ok)
        STATUS_ERROR          # general error condition (not ok)
    :error
        ERROR_RETURN          # return a status code (e.g. 'stop')
        ERROR_FILE            # file error: I/O, parse, recursion
        ERROR_UNDEF           # undefined variable value used
        ERROR_PERL            # error in [% PERL %] block
        ERROR_FILTER          # filter error
        ERROR_PLUGIN          # plugin error
    :chomp                  # for PRE_CHOMP and POST_CHOMP
        CHOMP_NONE            # do not remove whitespace
        CHOMP_ONE             # remove whitespace to newline
        CHOMP_ALL             # old name for CHOMP_ONE (deprecated)
        CHOMP_COLLAPSE        # collapse whitespace to a single space
        CHOMP_GREEDY          # remove all whitespace including newlines
    :debug
        DEBUG_OFF             # do nothing
        DEBUG_ON              # basic debugging flag
        DEBUG_UNDEF           # throw undef on undefined variables
        DEBUG_VARS            # general variable debugging
        DEBUG_DIRS            # directive debugging
        DEBUG_STASH           # general stash debugging
        DEBUG_CONTEXT         # context debugging
        DEBUG_PARSER          # parser debugging
        DEBUG_PROVIDER        # provider debugging
        DEBUG_PLUGINS         # plugins debugging
        DEBUG_FILTERS         # filters debugging
        DEBUG_SERVICE         # context debugging
        DEBUG_ALL             # everything
        DEBUG_CALLER          # add caller file/line info
        DEBUG_FLAGS           # bitmap used internally
    :all
        All the above constants.
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template, &quot;Exporter&quot;</p>
