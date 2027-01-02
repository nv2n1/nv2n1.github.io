---
title: "Message::Passing::Filter::Regexp(3)"
name: "message-passing-filter-regexp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-filter-regexp/"
description: "Message::Passing::Filter::Regexp – Regexp Capture Filter For Message::Passing"
---

<p>Message::Passing::Filter::Regexp – Regexp Capture Filter For Message::Passing</p> <h2>SYNOPSIS</h2>
<pre><code>    # regexfile
    [FORMAT]
    :default = %date %status %remotehost %domain %request %originhost %responsetime %upstreamtime %bytes %referer %ua %xff
    :nginxaccesslog = %date %status %remotehost %bytes %responsetime
    [REGEXP]
    %date = (?#=date)\[(?#=ts)\d{2}\/\w{3}\/\d{4}(?::\d{2}){3}(?#!ts) [-+]\d{4}\](?#!date)
    %status = (?#=status)\d+(?#!status)
    %remotehost = (?#=remotehost)\S+(?#!remotehost)
    %domain = (?#=domain).*?(?#!domain)
    %request = (?#=request)-|(?#=method)\w+(?#!method) (?#=url).*?(?#!url) (?#=version)HTTP/\d\.\d(?#!version)(?#!request)
    %originhost = (?#=originhost)-|(?#=oh).*?(?#!oh):\d+(?#!originhost)
    %responsetime = (?#=responsetime)-|.*?(?#!responsetime)
    %upstreamtime = (?#=upstreamtime).*?(?#!upstreamtime)
    %bytes = (?#=bytes)\d+(?#!bytes)
    %referer = (?#=referer)\"(?#=ref).*?(?#!ref)\"(?#!referer)
    %useragent = (?#=useragent)\"(?#=ua).*?(?#!ua)\"(?#!useragent)
    %xforwarderfor = (?#=xforwarderfor)\"(?#=xff).*?(?#!xff)\"(?#!xforwarderfor)
    # message-passing-cli
    use Message::Passing::DSL;
    run_message_server message_chain {
        output stdout =&gt; (
            class =&gt; 'STDOUT',
        );
        output elasticsearch =&gt; (
            class =&gt; 'ElasticSearch',
            elasticsearch_servers =&gt; ['127.0.0.1:9200'],
        );
        encoder("encoder",
            class =&gt; 'JSON',
            output_to =&gt; 'stdout',
            output_to =&gt; 'es',
        );
        filter regexp =&gt; (
            class =&gt; 'Regexp',
            format =&gt; ':nginxaccesslog',
            capture =&gt; [qw( ts status remotehost url oh responsetime upstreamtime bytes )]
            output_to =&gt; 'encoder',
        );
        filter logstash =&gt; (
            class =&gt; 'ToLogstash',
            output_to =&gt; 'regexp',
        );
        decoder decoder =&gt; (
            class =&gt; 'JSON',
            output_to =&gt; 'logstash',
        );
        input file =&gt; (
            class =&gt; 'FileTail',
            output_to =&gt; 'decoder',
        );
    };</code></pre><h2>DESCRIPTION</h2>
<p>This filter passes all incoming messages through with regexp captures.</p>
<p>Note it must be running after Message::Passing::Filter::ToLogstash because it don't process with json format but directly capture &quot;$message-&gt;{'@message'}&quot; data lines into &quot;%{ $message-&gt;{'@fields'} }&quot;</p> <h2>ATTRIBUTES</h2> <h3>regexfile</h3>
<p>Path of your regexfile. Default is /etc/message-passing/regexfile.</p> <h3>format</h3>
<p>Name of a defined format in your regexfile.</p> <h3>capture</h3>
<p>ArrayRef of regex names which you want to capture and has been defined in your regexfile. note delete the prefix &quot;%&quot;.</p> <h3>fromto</h3>
<p>HashRef of fields which you want capture from and to. Default as &quot;{ '@message' =&gt; '@fields' }&quot;.</p>
<p>If you set &quot;undef&quot; to one key, such field will exists directly in %$message.</p> <h2>SEE ALSO</h2>
<p>Idea steal from &lt;http://logstash.net&gt; Grok filter</p>
<p>Config Format see Config::Tiny</p> <h2>AUTHOR</h2>
<p>chenryn, &lt;rao.chenlin@gmail.com&lt;gt&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Alexander Hartmaier</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 by chenryn</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.14.2 or, at your option, any later version of Perl 5 you may have available.</p>
