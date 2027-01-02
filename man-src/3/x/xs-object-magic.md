---
title: "XS::Object::Magic(3)"
name: "xs-object-magic"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xs-object-magic/"
description: "XS::Object::Magic – Opaque, extensible XS pointer backed objects using \"sv_magic\""
---

<p>XS::Object::Magic – Opaque, extensible XS pointer backed objects using &quot;sv_magic&quot;</p> <h2>VERSION</h2>
<p>version 0.05</p> <h2>SYNOPSIS</h2>
<pre><code>        package MyObject;
        use XS::Object::Magic;
        sub new {
                my $class = shift;
                # create any object representation you like
                my $self = bless {}, $class;
                $self-&gt;build_struct;
                return $self;
        }
        # or using Moose
        package MyObject;
        use Moose;
        sub BUILD {
                shift-&gt;build_struct;
        }
        # then in XS
        MODULE = MyObject  PACKAGE = MyObject
        void build_struct (SV *self)
                PREINIT:
                        my_struct_t *thingy;
                CODE:
                        thingy = create_whatever();
                        /* note that we dereference self first. This
                         * can be done using an XS typemap of course */
                        xs_object_magic_attach_struct(aTHX_ SvRV(self), thingy);
        void foo (SV *self)
                PREINIT:
                        my_struct_t *thingy;
                INIT:
                        thingy = xs_object_magic_get_struct_rv(aTHX_ self);
                CODE:
                        my_struct_foo(thingy); /* delegate to C api */
        /* using typemap */
        void foo (my_struct_t *thingy)
                CODE:
                        my_struct_foo(thingy);
        /* or better yet */
        PREFIX = my_struct_
        void
        my_struct_foo (thingy)
                my_struct_t *thingy;
        /* don't forget a destructor */
        void
        DESTROY (my_struct_t *thingy)
                CODE:
                        Safefree(thingy);
                        /* note that xs_object_magic_get_struct() will
                         * still return a pointe which is now invalid */</code></pre><h2>DESCRIPTION</h2>
<p>This way of associating structs with Perl space objects is designed to supersede Perl's builtin &quot;T_PTROBJ&quot; with something that is designed to be:</p>
<dl> 
<dt>Extensible</dt> 
<dd>The association of the pointer using &quot;sv_magicext&quot; can be done on any data type, so you can associate C structs with any representation type. <p>This means that you can add pointers to any object (hand coded, Moose or otherwise), while still having instance data in regular hashes.</p> </dd> 
<dt>Opaque</dt> 
<dd>The C pointer is neither visible nor modifiable from Perl space. <p>This prevents accidental corruption which could lead to segfaults using &quot;T_PTROBJ&quot; (e.g. &quot;$$ptr_obj = 0&quot;).</p> </dd>
</dl> <h2>C API</h2>
<dl> 
<dt>void *xs_object_magic_get_struct_rv(aTHX_ SV *sv)</dt> 
<dd>When called on the object reference it will check that the &quot;sv&quot; is a reference, dereference it and return the associated pointer using &quot;xs_object_magic_get_struct&quot;. <p>Basically the same as &quot;xs_object_magic_get_struct(aTHX_ SvRV(sv)&quot; but croaks if no magic was found.</p> <p>Note that storing a &quot;NULL&quot; pointer will <b>not</b> cause an error.</p> </dd> 
<dt>void *xs_object_magic_get_struct(aTHX_ SV *sv)</dt> 
<dd>Fetches the pointer associated with &quot;sv&quot;. <p>Returns &quot;NULL&quot; if no pointer is found. There is no way to distinguish this from having a &quot;NULL&quot; pointer.</p> </dd> 
<dt>MAGIC *xs_object_magic_get_mg (aTHX_ SV *sv)</dt> 
<dd>Fetches the appropriate &quot;MAGIC&quot; entry for the struct pointer storage from &quot;sv&quot;. <p>This lets you manipulate &quot;mg-&quot;mg_ptr&gt; if you need to.</p> </dd> 
<dt>void xs_object_magic_attach_struct(aTHX_ SV *sv, void *ptr)</dt> 
<dd>Associates &quot;ptr&quot; with &quot;sv&quot; by adding a magic entry to &quot;sv&quot;.</dd> 
<dt>SV *xs_object_magic_create(aTHX_ void *ptr, HV *stash)</dt> 
<dd>Convenience function that creates a hash object blessed to &quot;stash&quot; and associates it with &quot;ptr&quot;. <p>Can be used to easily create a constructor:</p>  <pre>        SV *
        new(char *class)
                CODE:
                        RETVAL = xs_object_magic_create(
                                (void *)test_new(),
                                gv_stashpv(class, 0)
                        );
                OUTPUT: RETVAL
    </pre> </dd> 
<dt>int xs_object_magic_has_struct(aTHX_ SV *sv)</dt> 
<dd>Returns 1 if the SV has XS::Object::Magic magic, 0 otherwise.</dd> 
<dt>int xs_object_magic_has_struct_rv(aTHX_ SV *self)</dt> 
<dd>Returns 1 if the SV references an SV that has XS::Object::Magic magic, 0 otherwise. <p>This lets you write a quick predicate method, like:</p>  <pre>    void
    my_struct_has_struct (self)
            SV *self;
            PPCODE:
                    EXTEND(SP, 1);
                    if(xs_object_magic_has_struct_rv(aTHX_ self))
                            PUSHs(&amp;PL_sv_yes);
                    else
                            PUSHs(&amp;PL_sv_no);
    </pre> <p>Then you can check for the existence of your struct from the Perl side:</p>  <pre>    if( $object-&gt;has_struct ) { ... }
    </pre> </dd> 
<dt>int xs_object_magic_detach_struct(aTHX_ SV *sv, void *ptr)</dt> 
<dd>Removes the XS::Object::Magic magic with attached pointer &quot;ptr&quot; from the given SV. Returns the number of elements removed if something is removed, 0 otherwise. <p>Supplying NULL as &quot;ptr&quot; will result in all XS::Object::Magic magic being removed.</p> </dd> 
<dt>int xs_object_magic_detach_struct_rv(aTHX_ SV *self, void *ptr)</dt> 
<dd>Likes &quot;xs_object_magic_detach_struct&quot;, but takes a reference to the magic-containing SV instead of the SV itself. The reference to the SV is typically $self. <p>Returns 0 if the SV is not a reference, otherwise returns whatever &quot;xs_object_magic_detach_struct&quot; returns.</p> <p>&quot;ptr&quot; is passwd to xs_object_magic_detach_struct unmodified.</p> </dd>
</dl> <h2>TYPEMAP</h2>
<p>The included typemap provides a &quot;T_PTROBJ_MG&quot; entry which only supports the &quot;INPUT&quot; conversion.</p>
<p>This typemap entry lets you declare methods that are invoked directly on the associated pointer. In your own typemap add an entry:</p>

<pre>        TYPEMAP
        my_pointer_t *  T_PTROBJ_MG
</pre>
<p>and then you can use &quot;my_pointer_t&quot; as the argument type of the invocant:</p>

<pre>        I32
        method (self)
                my_pointer_t *self;
                CODE:
                        ...
</pre>
<p>Note that there is no &quot;OUTPUT&quot; conversion. In order to return your object you need to use ST(0) or some other means of getting the invocant.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=XS-Object-Magic&gt; (or bug-XS-Object-Magic@rt.cpan.org &lt;mailto:bug-XS-Object-Magic@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jonathan Rockway &lt;jon@jrock.us&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Emmanuel Rodriguez &lt;emmanuel.rodriguez@gmail.com&gt;</li> <li>Jeremiah C. Foster &lt;jeremiah@jeremiahfoster.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by יובל קוג'מן (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
