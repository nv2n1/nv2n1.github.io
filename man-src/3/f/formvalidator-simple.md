---
title: "FormValidator::Simple(3)"
name: "formvalidator-simple"
section: "3"
letter: "f"
url: "/docs/linux/man/3-formvalidator-simple/"
description: "FormValidator::Simple – validation with simple chains of constraints"
---

<p>FormValidator::Simple – validation with simple chains of constraints</p> <h2>SYNOPSIS</h2>
<pre><code>    my $query = CGI-&gt;new;
    $query-&gt;param( param1 =&gt; 'ABCD' );
    $query-&gt;param( param2 =&gt;  12345 );
    $query-&gt;param( mail1  =&gt; 'lyo.kato@gmail.com' );
    $query-&gt;param( mail2  =&gt; 'lyo.kato@gmail.com' );
    $query-&gt;param( year   =&gt; 2005 );
    $query-&gt;param( month  =&gt;   11 );
    $query-&gt;param( day    =&gt;   27 );
    my $result = FormValidator::Simple-&gt;check( $query =&gt; [
        param1 =&gt; ['NOT_BLANK', 'ASCII', ['LENGTH', 2, 5]],
        param2 =&gt; ['NOT_BLANK', 'INT'  ],
        mail1  =&gt; ['NOT_BLANK', 'EMAIL_LOOSE'],
        mail2  =&gt; ['NOT_BLANK', 'EMAIL_LOOSE'],
        { mails =&gt; ['mail1', 'mail2'       ] } =&gt; ['DUPLICATION'],
        { date  =&gt; ['year',  'month', 'day'] } =&gt; ['DATE'],
    ] );
    if ( $result-&gt;has_error ) {
        my $tt = Template-&gt;new({ INCLUDE_PATH =&gt; './tmpl' });
        $tt-&gt;process('template.html', { result =&gt; $result });
    }</code></pre><p>template example</p><pre><code>    [% IF result.has_error %]
    &lt;p&gt;Found Input Error&lt;/p&gt;
    &lt;ul&gt;
        [% IF result.missing('param1') %]
        &lt;li&gt;param1 is blank.&lt;/li&gt;
        [% END %]
        [% IF result.invalid('param1') %]
        &lt;li&gt;param1 is invalid.&lt;/li&gt;
        [% END %]
        [% IF result.invalid('param1', 'ASCII') %]
        &lt;li&gt;param1 needs ascii code.&lt;/li&gt;
        [% END %]
        [% IF result.invalid('param1', 'LENGTH') %]
        &lt;li&gt;input into param1 with characters that's length should be between two and five. &lt;/li&gt;
        [% END %]
    &lt;/ul&gt;
    [% END %]</code></pre><p>example2</p><pre><code>    [% IF result.has_error %]
    &lt;ul&gt;
        [% FOREACH key IN result.error %]
            [% FOREACH type IN result.error(key) %]
            &lt;li&gt;invalid: [% key %] - [% type %]&lt;/li&gt;
            [% END %]
        [% END %]
    &lt;/ul&gt;
    [% END %]</code></pre><h2>DESCRIPTION</h2>
<p>This module provides you a sweet way of form data validation with simple constraints chains. You can write constraints on single line for each input data.</p>
<p>This idea is based on Sledge::Plugin::Validator, and most of validation code is borrowed from this plugin.</p>
<p>(Sledge is a MVC web application framework: http://sl.edge.jp [Japanese] )</p>
<p>The result object this module returns behaves like Data::FormValidator::Results.</p> <h2>HOW TO SET PROFILE</h2>
<pre>    FormValidator::Simple-&gt;check( $q =&gt; [
        #profile
    ] );
</pre>
<p>Use 'check' method.</p>
<p>A hash reference includes input data, or an object of some class that has a method named 'param', for example CGI, is needed as first argument.</p>
<p>And set profile as array reference into second argument. Profile consists of some pairs of input data and constraints.</p>

<pre>    my $q = CGI-&gt;new;
    $q-&gt;param( param1 =&gt; 'hoge' );
    FormValidator::Simple-&gt;check( $q =&gt; [
        param1 =&gt; [ ['NOT_BLANK'], ['LENGTH', 4, 10] ],
    ] );
</pre>
<p>In this case, param1 is the name of a form element. and the array ref &quot;[ ['NOT_BLANK']... ]&quot; is a constraints chain.</p>
<p>Write constraints chain as arrayref, and you can set some constraints into it. In the last example, two constraints 'NOT_BLANK', and 'LENGTH' are set. Each constraints is should be set as arrayref, but in case the constraint has no argument, it can be written as scalar text.</p>

<pre>    FormValidator::Simple-&gt;check( $q =&gt; [
        param1 =&gt; [ 'NOT_BLANK', ['LENGTH', 4, 10] ],
    ] );
</pre>
<p>Now, in this sample 'NOT_BLANK' constraint is not an arrayref, but 'LENGTH' isn't. Because 'LENGTH' has two arguments, 4 and 10.</p> <h3>MULTIPLE DATA VALIDATION</h3>
<p>When you want to check about multiple input data, do like this.</p>

<pre>    my $q = CGI-&gt;new;
    $q-&gt;param( mail1 =&gt; 'lyo.kato@gmail.com' );
    $q-&gt;param( mail2 =&gt; 'lyo.kato@gmail.com' );
    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        { mails =&gt; ['mail1', 'mail2'] } =&gt; [ 'DUPLICATION' ],
    ] )
    [% IF result.invalid('mails') %]
    &lt;p&gt;mail1 and mail2 aren't same.&lt;/p&gt;
    [% END %]
</pre>
<p>and here's an another example.</p>

<pre>    my $q = CGI-&gt;new;
    $q-&gt;param( year  =&gt; 2005 );
    $q-&gt;param( month =&gt;   12 );
    $q-&gt;param(   day =&gt;   27 );
    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        { date =&gt; ['year', 'month', 'day'] } =&gt; [ 'DATE' ],
    ] );
    [% IF result.invalid('date') %]
    &lt;p&gt;Set correct date.&lt;/p&gt;
    [% END %]
</pre> <h3>FLEXIBLE VALIDATION</h3>
<pre>    my $valid = FormValidator::Simple-&gt;new();
    $valid-&gt;check( $q =&gt; [ 
        param1 =&gt; [qw/NOT_BLANK ASCII/, [qw/LENGTH 4 10/] ],
    ] );
    $valid-&gt;check( $q =&gt; [
        param2 =&gt; [qw/NOT_BLANK/],
    ] );
    my $results = $valid-&gt;results;
    if ( found some error... ) {
        $results-&gt;set_invalid('param3' =&gt; 'MY_ERROR');
    }
</pre>
<p>template example</p>

<pre>    [% IF results.invalid('param1') %]
    ...
    [% END %]
    [% IF results.invalid('param2') %]
    ...
    [% END %]
    [% IF results.invalid('param3', 'MY_ERROR') %]
    ...
    [% END %]
</pre> <h2>HOW TO SET OPTIONS</h2>
<p>Option setting is needed by some validation, especially in plugins.</p>
<p>You can set them in two ways.</p>

<pre>    FormValidator::Simple-&gt;set_option(
        dbic_base_class =&gt; 'MyProj::Model::DBIC',
        charset         =&gt; 'euc',
    );
</pre>
<p>or</p>

<pre>    $valid = FormValidator::Simple-&gt;new(
        dbic_base_class =&gt; 'MyProj::Model::DBIC',
        charset         =&gt; 'euc',
    );
    $valid-&gt;check(...)
</pre> <h2>VALIDATION COMMANDS</h2>
<p>You can use follow variety validations. and each validations can be used as negative validation with 'NOT_' prefix.</p>

<pre>    FormValidator::Simple-&gt;check( $q =&gt; [ 
        param1 =&gt; [ 'INT', ['LENGTH', 4, 10] ],
        param2 =&gt; [ 'NOT_INT', ['NOT_LENGTH', 4, 10] ],
    ] );
</pre>
<dl> 
<dt>SP</dt> 
<dd>check if the data has space or not.</dd> 
<dt>INT</dt> 
<dd>check if the data is integer or not.</dd> 
<dt>UINT</dt> 
<dd>unsigined integer check. for example, if -1234 is input, the validation judges it invalid.</dd> 
<dt>DECIMAL</dt> 
<dd> <pre>    $q-&gt;param( 'num1' =&gt; '123.45678' );
    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        num1 =&gt; [ ['DECIMAL', 3, 5] ],
    ] );
    </pre> <p>each numbers (3,5) mean maximum digits before/after '.'</p> </dd> 
<dt>ASCII</dt> 
<dd>check is the data consists of only ascii code.</dd> 
<dt>LENGTH</dt> 
<dd>check the length of the data.  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        param1 =&gt; [ ['LENGTH', 4] ],
    ] );
    </pre> <p>check if the length of the data is 4 or not.</p>  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        param1 =&gt; [ ['LENGTH', 4, 10] ],
    ] );
    </pre> <p>when you set two arguments, it checks if the length of data is in the range between 4 and 10.</p> </dd> 
<dt>HTTP_URL</dt> 
<dd>verify it is a http(s)-url  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        param1 =&gt; [ 'HTTP_URL' ],
    ] );
    </pre> </dd> 
<dt>SELECTED_AT_LEAST</dt> 
<dd>verify the quantity of selected parameters is counted over allowed minimum.  <pre>    &lt;input type=&quot;checkbox&quot; name=&quot;hobby&quot; value=&quot;music&quot; /&gt; Music
    &lt;input type=&quot;checkbox&quot; name=&quot;hobby&quot; value=&quot;movie&quot; /&gt; Movie
    &lt;input type=&quot;checkbox&quot; name=&quot;hobby&quot; value=&quot;game&quot;  /&gt; Game
    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        hobby =&gt; ['NOT_BLANK', ['SELECTED_AT_LEAST', 2] ],
    ] );
    </pre> </dd> 
<dt>REGEX</dt> 
<dd>check with regular expression.  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        param1 =&gt; [ ['REGEX', qr/^hoge$/ ] ],
    ] );
    </pre> </dd> 
<dt>DUPLICATION</dt> 
<dd>check if the two data are same or not.  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        { duplication_check =&gt; ['param1', 'param2'] } =&gt; [ 'DUPLICATION' ],
    ] );
    </pre> </dd> 
<dt>EMAIL</dt> 
<dd>check with Email::Valid.</dd> 
<dt>EMAIL_MX</dt> 
<dd>check with Email::Valid, including mx check.</dd> 
<dt>EMAIL_LOOSE</dt> 
<dd>check with Email::Valid::Loose.</dd> 
<dt>EMAIL_LOOSE_MX</dt> 
<dd>check with Email::Valid::Loose, including mx check.</dd> 
<dt>DATE</dt> 
<dd>check with Date::Calc  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        { date =&gt; [qw/year month day/] } =&gt; [ 'DATE' ]
    ] );
    </pre> </dd> 
<dt>TIME</dt> 
<dd>check with Date::Calc  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        { time =&gt; [qw/hour min sec/] } =&gt; ['TIME'],
    ] );
    </pre> </dd> 
<dt>DATETIME</dt> 
<dd>check with Date::Calc  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        { datetime =&gt; [qw/year month day hour min sec/] } =&gt; ['DATETIME']
    ] );
    </pre> </dd> 
<dt>DATETIME_STRPTIME</dt> 
<dd>check with DateTime::Format::Strptime.  <pre>    my $q = CGI-&gt;new;
    $q-&gt;param( datetime =&gt; '2006-04-26T19:09:21+0900' );
    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
      datetime =&gt; [ [ 'DATETIME_STRPTIME', '%Y-%m-%dT%T%z' ] ],
    ] );
    </pre> </dd> 
<dt>DATETIME_FORMAT</dt> 
<dd>check with DateTime::Format::***. for example, DateTime::Format::HTTP, DateTime::Format::Mail, DateTime::Format::MySQL and etc.  <pre>    my $q = CGI-&gt;new;
    $q-&gt;param( datetime =&gt; '2004-04-26 19:09:21' );
    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
      datetime =&gt; [ [qw/DATETIME_FORMAT MySQL/] ],
    ] );
    </pre> </dd> 
<dt>GREATER_THAN</dt> 
<dd>numeric comparison  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        age =&gt; [ ['GREATER_THAN', 25] ],
    ] );
    </pre> </dd> 
<dt>LESS_THAN</dt> 
<dd>numeric comparison  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        age =&gt; [ ['LESS_THAN', 25] ],
    ] );
    </pre> </dd> 
<dt>EQUAL_TO</dt> 
<dd>numeric comparison  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        age =&gt; [ ['EQUAL_TO', 25] ],
    ] );
    </pre> </dd> 
<dt>BETWEEN</dt> 
<dd>numeric comparison  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        age =&gt; [ ['BETWEEN', 20, 25] ],
    ] );
    </pre> </dd> 
<dt>ANY</dt> 
<dd>check if there is not blank data in multiple data.  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [ 
        { some_data =&gt; [qw/param1 param2 param3/] } =&gt; ['ANY']
    ] );
    </pre> </dd> 
<dt>IN_ARRAY</dt> 
<dd>check if the food ordered is in menu  <pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        food =&gt; [ ['IN_ARRAY', qw/noodle soba spaghetti/] ],
    ] };
    </pre> </dd>
</dl> <h2>HOW TO LOAD PLUGINS</h2>
<pre>    use FormValidator::Simple qw/Japanese CreditCard/;
</pre>
<p>FormValidator::Simple::Plugin::Japanese, FormValidator::Simple::Plugin::CreditCard are loaded.</p>
<p>or use 'load_plugin' method.</p>

<pre>    use FormValidator::Simple;
    FormValidator::Simple-&gt;load_plugin('FormValidator::Simple::Plugin::CreditCard');
</pre>
<p>If you want to load plugin which name isn't in FormValidator::Simple::Plugin namespace, use +.</p>

<pre>    use FormValidator::Simple qw/+MyApp::ValidatorPlugin/;
</pre> <h2>MESSAGE HANDLING</h2>
<p>You can custom your own message with key and type.</p>

<pre>    [% IF result.has_error %]
        [% FOREACH key IN result.error %]
            [% FOREACH type IN result.error(key) %]
            &lt;p&gt;error message:[% type %] - [% key %]&lt;/p&gt;
            [% END %]
        [% END %]
    [% END %]
</pre>
<p>And you can also set messages configuration before. You can prepare configuration as hash reference.</p>

<pre>    FormValidator::Simple-&gt;set_messages( {
        action1 =&gt; {
            name =&gt; {
                NOT_BLANK =&gt; 'input name!',
                LENGTH    =&gt; 'input name (length should be between 0 and 10)!',
            },
            email =&gt; {
                DEFAULT =&gt; 'input correct email address!',
            },
        },
    } );
</pre>
<p>or a YAML file.</p>

<pre>    # messages.yml
    DEFAULT:
        name:
            DEFAULT: name is invalid!
    action1:
        name:
            NOT_BLANK: input name!
            LENGTH: input name(length should be between 0 and 10)!
        email:
            DEFAULT: input correct email address!
    action2:
        name:
            DEFAULT: ...
            
    # in your perl-script, set the file's path.
    FormValidator::Simple-&gt;set_messages('messages.yml');
</pre>
<p>DEFAULT is a special type. If it can't find setting for indicated validation-type, it uses message set for DEFAULT.</p>
<p>after setting, execute <b>check()</b>,</p>

<pre>    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        name  =&gt; [qw/NOT_BLANK/, [qw/LENGTH 0 10/] ],
        email =&gt; [qw/NOT_BLANK EMAIL_LOOSE/, [qw/LENGTH 0 20/] ],
    ] );
    # matching result and messages for indicated action.
    my $messages = $result-&gt;messages('action1');
    foreach my $message ( @$messages ) {
        print $message, &quot;\n&quot;;
    }
    # or you can get messages as hash style.
    # each fieldname is the key
    my $field_messages = $result-&gt;field_messages('action1');
    if ($field_messages-&gt;{name}) {
        foreach my $message ( @{ $field_messages-&gt;{name} } ) {
            print $message, &quot;\n&quot;;
        }
    }
</pre>
<p>When it can't find indicated action, name, and type, it searches proper message from DEFAULT action. If in template file,</p>

<pre>    [% IF result.has_error %]
        [% FOREACH msg IN result.messages('action1') %]
        &lt;p&gt;[% msg %]&lt;/p&gt;
        [% END %]
    [% END %]
</pre>
<p>you can set each message format.</p>

<pre>    FormValidator::Simple-&gt;set_message_format('&lt;p&gt;%s&lt;/p&gt;');
    my $result = FormValidator::Simple-&gt;check( $q =&gt; [
        ...profile
    ] );
    [% IF result.has_error %]
        [% result.messages('action1').join(&quot;\n&quot;) %]
    [% END %]
</pre> <h2>RESULT HANDLING</h2>
<p>See FormValidator::Simple::Results</p> <h2>FLAGGED UTF-8</h2>
<p>If you set encoding like follows, it automatically decode the result messages.</p>

<pre>    FormValidtor::Simple-&gt;set_mesasges_decode_from('utf-8');
</pre> <h2>SEE ALSO</h2>
<p>Data::FormValidator</p>
<p>http://sl.edge.jp/ (Japanese)</p>
<p>http://sourceforge.jp/projects/sledge</p> <h2>AUTHOR</h2>
<p>Lyo Kato &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
