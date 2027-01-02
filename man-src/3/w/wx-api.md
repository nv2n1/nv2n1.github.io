---
title: "Wx::Api(3)"
name: "wx-api"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-api/"
description: "API – wxPerl extension API documentation"
---

<p>API – wxPerl extension API documentation</p> <h2>DESCRIPTION</h2> <h3>WXPL_API_VERSION</h3>
<p>An integer value used to differentiate wxPerl versions, it is guaranteed to be non-decreasing. wxPerl 0.15 value is 0150; wxPerl 1.00 value will be 1000, wxPerl 2.12 value will be 2120.</p>
<p><i>Introduced in wxPerl 0.15</i></p> <h3>wxPli_create_evthandler</h3>
<pre>  SV* wxPli_create_evthandler( pTHX_ wxEvtHandler* object,
                               const char* classname );
</pre>
<p>Creates a new hash reference, blessed into &quot;classname&quot;, and binds&quot;object&quot; to it.</p>
<p><i>Introduced in wxPerl 0.16</i></p> <h3>wxPli_evthandler_2_sv</h3>
<pre>  SV* wxPli_evthandler_2_sv( pTHX_ SV* var, wxEvtHandler* evth );
</pre>
<p>Same as wxPli_object_2_sv, but works with &quot;wxEvtHandler&quot;-derived classes, which includes all &quot;wxWindow&quot;-derived classes.</p>
<p><i>Introduced in wxPerl 0.16</i></p> <h3>wxPli_get_class</h3>
<pre>  const char* wxPli_get_class( pTHX_ SV* ref );
</pre>
<p>The C++ equivalent of &quot;$class = ref( $obj ) || $obj&quot;; the pointer returned by the function is potentially temporary.</p> <h3>wxPli_non_object_2_sv</h3>
<pre>  SV* wxPli_non_object_2_sv( pTHX_ SV* var, void* data, const char* package );
</pre>
<p>Binds a generic pointer to an &quot;SV*&quot;, and returns it; the new binding is blessed into the given &quot;package&quot;.</p>
<p><i>Introduced before wxPerl 0.14</i></p> <h3>wxPli_object_2_sv</h3>
<pre>  SV* wxPli_object_2_sv( pTHX_ SV* var, wxObject* object );
</pre>
<p>Binds a &quot;wxObject*&quot; pointer to an &quot;SV*&quot;, and returns it. If the object is already bound to an &quot;SV*&quot;, returns a reference to the existing &quot;SV*&quot;, otherwise, it creates a new binding; in the latter case, the new &quot;SV*&quot; is blessed into a package obtained through the wxWidgets RTTI system.</p>
<p><i>Introduced before wxPerl 0.14</i></p> <h3>wxPli_push_arguments</h3>
<pre>  void wxPli_push_arguments( pTHX_ SV*** stack, const char* argtypes, ... );
  // example
  wxPli_push_arguments( aTHX_ SP, &quot;iP&quot;, 12, &quot;foo&quot; );
</pre>
<p>Pushes a variable number of arguments on the perl stack, it is useful for passing parameters to a Perl function. The &quot;argtypes&quot; string describes the types of subsequent arguments, each character of the string specifying the type of a single argument. Possible values are:</p>
<dl> 
<dt>b</dt> 
<dd>a &quot;bool&quot; value</dd> 
<dt>i</dt> 
<dd>an &quot;int&quot; value</dd> 
<dt>l</dt> 
<dd>a &quot;long&quot; value</dd> 
<dt>L</dt> 
<dd>an &quot;unsigned long&quot; value</dd> 
<dt>d</dt> 
<dd>a &quot;double&quot; value</dd> 
<dt>p</dt> 
<dd>a &quot;char*&quot; value</dd> 
<dt>w</dt> 
<dd>a &quot;wxChar*&quot; value</dd> 
<dt>P</dt> 
<dd>a &quot;wxString*&quot; value</dd> 
<dt>S</dt> 
<dd>a &quot;SV*&quot;, a <b>copy</b> of the SV is pushed on the stack</dd> 
<dt>s</dt> 
<dd>a &quot;SV*&quot;, the pointer itself is pushed on the stack</dd> 
<dt>O</dt> 
<dd>a &quot;wxObject*&quot;, the function will internally call &quot;wxPli_object_2_sv&quot; and push the result on the stack.</dd> 
<dt>o</dt> 
<dd>this is the only type that uses 2 parameters: the first is a &quot;void*&quot;, the second a &quot;char*&quot;; the function will internally call &quot;wxPli_non_object_2_sv&quot; and push the result on the stack.</dd>
</dl>
<p><i>Introduced before wxPerl 0.14</i></p> <h3>wxPli_sv_2_object</h3>
<pre>  void* wxPli_sv_2_object( pTHX_ SV* scalar, const char* classname );
</pre>
<p>Extracts a bound pointer from a perl reference, checking that the reference belongs to the correct class (<b>die()</b>s on failure), and returns it. If &quot;classname&quot; is &quot;NULL&quot;, the check is not done.</p>
<p><i>Introduced before wxPerl 0.14</i></p> <h3>wxPli_wxChar_2_sv</h3>
<pre>  SV* wxPli_wxChar_2_sv( pTHX_ const wxChar* str, SV* out );
</pre>
<p>Stores a string into a &quot;SV*&quot;, and returns the &quot;SV*&quot;.</p>
<p><i>Introduced before wxPerl 0.14</i></p> <h3>wxPli_wxString_2_sv</h3>
<pre>  SV* wxPli_wxString_2_sv( pTHX_ const wxString&amp; str, SV* out );
</pre>
<p>Stores a string into a &quot;SV*&quot;, and returns the &quot;SV*&quot;.</p>
<p><i>Introduced before wxPerl 0.14</i></p> <h2>AUTHOR</h2>
<p>Mattia Barbon &lt;mbarbon at cpan dot org&gt;</p>
