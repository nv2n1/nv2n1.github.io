---
title: "SOAP::WSDL::Generator::PrefixResolver(3)"
name: "soap-wsdl-generator-prefixresolver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-generator-prefixresolver/"
description: "SOAP::WSDL::Generator::PrefixResolver – prefixes for different classes"
---

<p>SOAP::WSDL::Generator::PrefixResolver – prefixes for different classes</p> <h2>SYNOPSIS</h2>
<p>If you want to create your custom prefix resolver:</p><pre><code> package MyPrefixResolver;
 use strict; use warnings;
 use base qw(SOAP::WSDL::Generator::PrefixResolver);
 sub resolve_prefix {
     my ($self, $type, $namespace, $node) = @_;
     # return something special
     return $self-&gt;SUPER::resolve_prefix($type, $namespace, $node);
 }</code></pre><p>When generating code:</p><pre><code> use MyPrefixResolver;
 use SOAP::WSDL::Generator::XSD;
 my $generator = SOAP::WSDL::Generator::Template::XSD-&gt;new({
    prefix_resolver_class =&gt; 'MyPrefixResolver',
 });</code></pre><h2>DESCRIPTION</h2>
<p>Prefix resolver class for SOAP::WSDL's code generator. You may subclass it to apply some custom prefix resolving logic.</p>
<p>Subclasses must implement the following methods:</p>
<dl> 
<dt>•</dt> 
<dd>resolve_prefix  <pre> sub resolve_prefix {
    my ($self, $namespace, $node) = @_;
    # ...
 }
    </pre> <p>resolve_prefix is expected to return a (perl class) prefix. It is called with the following parameters:</p>  <pre> NAME       DESCRIPTION
 -----------------------------------------------------------------------------
 type       One of (server|interface|typemap|type|element|attribute)
 namespace  The targetNamespace of the node to generate a prefix for.
 node       The node to generate a prefix for
    </pre> <p>You usually just need type and namespace for prefix resolving. node is provided for rather funky setups, where you have to choose different prefixes based on type names or whatever.</p> <p>Node may be of any of the following classes:</p>  <pre> SOAP::WSDL::Service
 SOAP::WSDL::XSD::Attribute
 SOAP::WSDL::XSD::Element
 SOAP::WSDL::XSD::Type
    </pre> <p>Note that both namespace and node may be undef - you should test for definedness before doing anything fancy with them.</p> <p>If you want your prefixes to represent perl class hierarchies, they should end with '::'.</p> <p>Example:</p> <p>Imagine you're generating interfaces for the Acme Pet Shop. Acme Corp. has set up their datatypes to be global across all interfaces (and products), while elements are local to the product (the Pet Shop in the example). All elements are in the urn:Acme namespace.</p> <p>In addition, there are types in the namespace urn:Acme:Goods, which should go into the same namespace as types, but be prefixed with 'Goods_'</p> <p>You may want prefixes (roughly) like this:</p>  <pre> Interfaces:        Acme::Client::PetShop::
 Server:            Acme::Server::PetShop::
 Types:             Acme::Types::
 Types (Goods):     Acme::Types::Goods_
 Elements:          Acme::Elements::PetShop::
 Typemaps:          Acme::Typemaps::PetShop::
    </pre> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>You cannot suffix your types by some rule yet...</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 583 $
 $LastChangedBy: kutterma $
 $Id: $
 $HeadURL: $
</pre>
