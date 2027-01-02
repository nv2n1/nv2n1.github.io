---
title: "Wx::NewClass(3)"
name: "wx-newclass"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wx-newclass/"
description: "NewClass – adding a new class to wxPerl"
---

<p>NewClass – adding a new class to wxPerl</p> <h2>CHECKLIST</h2>
<ul> <li>Are there constants or events that need to be wrapped? <p>see &quot;CONSTANTS&quot; and &quot;EVENTS&quot;.</p> </li> <li>Is the class is derived from wxObject, from wxEvtHandler or from another class? <p>see &quot;CHOOSING A TYPEMAP&quot;.</p> </li> <li>Are class instances destroyed by wxWidgets or should they be garbage collected like normal Perl objects? <p>see &quot;DESTRUCTORS AND THREADS&quot;.</p> </li> <li>Does the class have overloaded methods? <p>see &quot;OVERLOADING&quot;.</p> </li> <li>Does the class have virtual methods that should be overridable from Perl? <p>see &quot;VIRTUAL METHODS&quot;.</p> </li>
</ul> <h2>SKELETON</h2>
<p>Add a new file <i>XS/NewClass.xsp</i> and update the <i>MANIFEST</i>. Choose a relevant <i>.xs</i> file in the top level directory (eg. <i>Controls.xs</i>) and add this line:</p>

<pre>    INCLUDE_COMMAND: $^X -MExtUtils::XSpp::Cmd -e xspp -- -t typemap.xsp XS/NewClass.xsp
</pre>
<p>A skeleton for <i>NewClass.xsp</i>:</p>

<pre>    %module{Wx};
    #include &lt;wx/newclass.h&gt; // use the relevant wxWidgets header(s)
    %name{Wx::NewClass} class wxNewClass : public wxSomeBaseClass
    {
        # constructors see the CONSTRUCTORS section
        wxNewClass( wxWindow* some_window, const wxString&amp; str );
        # destructors
        ~wxNewClass();
        # methods
        wxString GetString() const;
        void SetString( const wxString&amp; str );
    };
</pre>
<p>Add the typemap definition to <i>typemap.tmpl</i>. See &quot;CHOOSING A TYPEMAP&quot;.</p>
<p>If adding a class related to one of the wxPerl submodules (&quot;Wx::RichText&quot;, &quot;Wx::Html&quot;, ...) add the <i>.xsp</i> file to the relevant subdirectory and modify the <i>.xs</i> and <i>typemap</i> files in that subdirectory.</p> <h2>CHOOSING A TYPEMAP</h2>
<p>There are five typemaps that should work for most wxWidgets objects:</p>
<ul> <li>&quot;O_NON_WXOBJECT&quot; <p>for all classes that do not derive from &quot;wxObject&quot; AND do not need to be garbage collected.</p> </li> <li>&quot;O_NON_WXOBJECT_THR&quot; <p>for all classes that do not derive from &quot;wxObject&quot; AND need to be garbage collected (see &quot;DESTRUCTORS AND THREADS&quot;).</p> </li> <li>&quot;O_WXOBJECT&quot; <p>for all classes that derive from &quot;wxObject&quot; AND do not need to be garbage collected.</p> </li> <li>&quot;O_WXOBJECT_THR&quot; <p>for all classes derived from &quot;wxObject&quot; AND need to be garbage collected (see &quot;DESTRUCTORS AND THREADS&quot;).</p> </li> <li>&quot;O_WXEVTHANDLER&quot; <p>for all classes that derive from &quot;wxEvtHandler&quot;. See also &quot;CONSTRUCTORS&quot;.</p> </li>
</ul> <h2>CONSTRUCTORS</h2>
<p>For &quot;O_WXEVTHANDLER&quot; typemaps, there is some additional code that needs to be added to the constructor:</p>

<pre>    wxNewClass( wxWindow* some_window, const wxString&amp; str )
        %code{% RETVAL = new wxNewClass( some_window, str );
                wxPli_create_evthandler( aTHX_ RETVAL, CLASS );
                %};
</pre> <h2>DESTRUCTORS AND THREADS</h2>
<p>For many classes not derived from &quot;wxEvtHandler&quot; you need to add a destructor to free the C++ object when the Perl object is garbage collected. At the XS++ level this means adding</p>

<pre>    ~wxNewClass();
</pre>
<p>to the class definition, but there is a catch: the Perl threading model.</p>
<p>Without going into details, this is needed for Perl threads compatibility:</p>
<ul> <li>Use the correct typemap <p>choose either &quot;O_NON_WXOBJECT_THR&quot; or &quot;O_WXOBJECT_THR&quot;.</p> </li> <li>Implement a &quot;CLONE&quot; method <p>add this code inside the class declaration:</p>  <pre>    %{
    static void
    wxNewClass::CLONE()
      CODE:
        wxPli_thread_sv_clone( aTHX_ CLASS, (wxPliCloneSV)wxPli_detach_object );
    %}
    </pre> </li> <li>Fix the destructor. <p>modify the destructor like this:</p>  <pre>    ~wxNewClass()
        %code%{  wxPli_thread_sv_unregister( aTHX_ &quot;Wx::NewClass&quot;, THIS, ST(0) );
                 delete THIS;
                 %};
    </pre> </li>
</ul> <h2>VIRTUAL METHODS</h2>
<p>The wrapping of virtual functions whose arguments are simple C++ types (integrals, bool, floating point) and common wxWidgets types (wxString) should be automatic: at the top of the file, load the plugin that handles virtual methods</p>

<pre>    %loadplugin{build::Wx::XSP::Virtual};
</pre>
<p>and decorate virtual/pure virtual methods using the %Virtual directive</p>

<pre>    // pure virtual
    virtual wxString GetTitle() const = 0 %Virtual{pure};
    // virtual, not pure
    virtual int GetBestFittingWidth(unsigned int idx) const %Virtual;
</pre>
<p>If the class contains pure virtual methods, it will be marked as abstract, and it will have no constructors.</p>
<p>For abstract classes, XS++ will create an additional Perl-level class, called &quot;Wx::Pl&lt;classname&gt;&quot;; in order to override the virtual methods, you must derive from this class, and not from &quot;Wx::&lt;classname&gt;&quot;.</p>
<p>TODO allow changing the default behaviour for abstract/concrete classes</p>
<p>TODO allow overriding the class name</p>
<p>TODO allow specifying custom code</p>
<p>TODO handle multiple return values</p>
<p>TODO customized type mapping</p>
