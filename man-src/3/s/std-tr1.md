---
title: "std::tr1(3)"
name: "std-tr1"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-tr1/"
description: "std::tr1 – ISO C++ TR1 entities toplevel namespace is std::tr1."
---

<p>std::tr1 – ISO C++ TR1 entities toplevel namespace is std::tr1.</p>
 <h2>SYNOPSIS</h2>
<h3>Namespaces</h3><p>namespace __detail Implementation details not part of the namespace std::tr1 interface.</p><h3>Functions</h3><pre><code>template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; acos (const std::complex&lt; _Tp &gt; &amp;__z)
acos(__z) [8.1.2]. template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; acosh (const std::complex&lt; _Tp &gt; &amp;__z)
acosh(__z) [8.1.5]. template&lt;typename _Tp&gt; _Tp arg (const complex&lt; _Tp &gt; &amp;)
Return phase angle of z. template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; asin (const std::complex&lt; _Tp &gt; &amp;__z)
asin(__z) [8.1.3]. template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; asinh (const std::complex&lt; _Tp &gt; &amp;__z)
asinh(__z) [8.1.6]. template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type assoc_laguerre (unsigned int __n, unsigned int __m, _Tp __x)
5.2.1.1 Associated Laguerre polynomials. float assoc_laguerref (unsigned int __n, unsigned int __m, float __x)
long double assoc_laguerrel (unsigned int __n, unsigned int __m, long double __x)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type assoc_legendre (unsigned int __l, unsigned int __m, _Tp __x)
5.2.1.2 Associated Legendre functions. float assoc_legendref (unsigned int __l, unsigned int __m, float __x)
long double assoc_legendrel (unsigned int __l, unsigned int __m, long double __x)
template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; atan (const std::complex&lt; _Tp &gt; &amp;__z)
atan(__z) [8.1.4]. template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; atanh (const std::complex&lt; _Tp &gt; &amp;__z)
atanh(__z) [8.1.7]. template&lt;typename _Tpx, typename _Tpy&gt; __gnu_cxx::__promote_2&lt; _Tpx, _Tpy &gt;::__type beta (_Tpx __x, _Tpy __y)
5.2.1.3 Beta functions. float betaf (float __x, float __y)
long double betal (long double __x, long double __y)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type comp_ellint_1 (_Tp __k)
5.2.1.4 Complete elliptic integrals of the first kind. float comp_ellint_1f (float __k)
long double comp_ellint_1l (long double __k)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type comp_ellint_2 (_Tp __k)
5.2.1.5 Complete elliptic integrals of the second kind. float comp_ellint_2f (float __k)
long double comp_ellint_2l (long double __k)
template&lt;typename _Tp, typename _Tpn&gt; __gnu_cxx::__promote_2&lt; _Tp, _Tpn &gt;::__type comp_ellint_3 (_Tp __k, _Tpn __nu)
5.2.1.6 Complete elliptic integrals of the third kind. float comp_ellint_3f (float __k, float __nu)
long double comp_ellint_3l (long double __k, long double __nu)
template&lt;typename _Tpa, typename _Tpc, typename _Tp&gt; __gnu_cxx::__promote_3&lt; _Tpa, _Tpc, _Tp &gt;::__type conf_hyperg (_Tpa __a, _Tpc __c, _Tp __x)
5.2.1.7 Confluent hypergeometric functions. float conf_hypergf (float __a, float __c, float __x)
long double conf_hypergl (long double __a, long double __c, long double __x)
template&lt;typename _Tp&gt; std::complex&lt; typename __gnu_cxx::__promote&lt; _Tp &gt;::__type &gt; conj (_Tp __x)
template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; conj (const std::complex&lt; _Tp &gt; &amp;__z)
template&lt;typename _Tpnu, typename _Tp&gt; __gnu_cxx::__promote_2&lt; _Tpnu, _Tp &gt;::__type cyl_bessel_i (_Tpnu __nu, _Tp __x)
5.2.1.8 Regular modified cylindrical Bessel functions. float cyl_bessel_if (float __nu, float __x)
long double cyl_bessel_il (long double __nu, long double __x)
template&lt;typename _Tpnu, typename _Tp&gt; __gnu_cxx::__promote_2&lt; _Tpnu, _Tp &gt;::__type cyl_bessel_j (_Tpnu __nu, _Tp __x)
5.2.1.9 Cylindrical Bessel functions (of the first kind). float cyl_bessel_jf (float __nu, float __x)
long double cyl_bessel_jl (long double __nu, long double __x)
template&lt;typename _Tpnu, typename _Tp&gt; __gnu_cxx::__promote_2&lt; _Tpnu, _Tp &gt;::__type cyl_bessel_k (_Tpnu __nu, _Tp __x)
5.2.1.10 Irregular modified cylindrical Bessel functions. float cyl_bessel_kf (float __nu, float __x)
long double cyl_bessel_kl (long double __nu, long double __x)
template&lt;typename _Tpnu, typename _Tp&gt; __gnu_cxx::__promote_2&lt; _Tpnu, _Tp &gt;::__type cyl_neumann (_Tpnu __nu, _Tp __x)
5.2.1.11 Cylindrical Neumann functions. float cyl_neumannf (float __nu, float __x)
long double cyl_neumannl (long double __nu, long double __x)
template&lt;typename _Tp, typename _Tpp&gt; __gnu_cxx::__promote_2&lt; _Tp, _Tpp &gt;::__type ellint_1 (_Tp __k, _Tpp __phi)
5.2.1.12 Incomplete elliptic integrals of the first kind. float ellint_1f (float __k, float __phi)
long double ellint_1l (long double __k, long double __phi)
template&lt;typename _Tp, typename _Tpp&gt; __gnu_cxx::__promote_2&lt; _Tp, _Tpp &gt;::__type ellint_2 (_Tp __k, _Tpp __phi)
5.2.1.13 Incomplete elliptic integrals of the second kind. float ellint_2f (float __k, float __phi)
long double ellint_2l (long double __k, long double __phi)
template&lt;typename _Tp, typename _Tpn, typename _Tpp&gt; __gnu_cxx::__promote_3&lt; _Tp, _Tpn, _Tpp &gt;::__type ellint_3 (_Tp __k, _Tpn __nu, _Tpp __phi)
5.2.1.14 Incomplete elliptic integrals of the third kind. float ellint_3f (float __k, float __nu, float __phi)
long double ellint_3l (long double __k, long double __nu, long double __phi)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type expint (_Tp __x)
5.2.1.15 Exponential integrals. float expintf (float __x)
long double expintl (long double __x)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type fabs (_Tp __x)
template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; fabs (const std::complex&lt; _Tp &gt; &amp;__z)
fabs(__z) [8.1.8]. float fabs (float __x)
long double fabs (long double __x)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type hermite (unsigned int __n, _Tp __x)
5.2.1.16 Hermite polynomials. float hermitef (unsigned int __n, float __x)
long double hermitel (unsigned int __n, long double __x)
template&lt;typename _Tpa, typename _Tpb, typename _Tpc, typename _Tp&gt; __gnu_cxx::__promote_4&lt; _Tpa, _Tpb, _Tpc, _Tp &gt;::__type hyperg (_Tpa __a, _Tpb __b, _Tpc __c, _Tp __x)
5.2.1.17 Hypergeometric functions. float hypergf (float __a, float __b, float __c, float __x)
long double hypergl (long double __a, long double __b, long double __c, long double __x)
template&lt;typename _Tp&gt; constexpr _Tp imag (const complex&lt; _Tp &gt; &amp;__z)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type laguerre (unsigned int __n, _Tp __x)
5.2.1.18 Laguerre polynomials. float laguerref (unsigned int __n, float __x)
long double laguerrel (unsigned int __n, long double __x)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type legendre (unsigned int __n, _Tp __x)
5.2.1.19 Legendre polynomials. float legendref (unsigned int __n, float __x)
long double legendrel (unsigned int __n, long double __x)
template&lt;typename _Tp&gt; _Tp constexpr norm (const complex&lt; _Tp &gt; &amp;)
Return z magnitude squared. template&lt;typename _Tp&gt; complex&lt; _Tp &gt; polar (const _Tp &amp;, const _Tp &amp;=0)
Return complex with magnitude rho and angle theta. template&lt;typename _Tp, typename _Up&gt; std::complex&lt; typename __gnu_cxx::__promote_2&lt; _Tp, _Up &gt;::__type &gt; polar (const _Tp &amp;__rho, const _Up &amp;__theta)
template&lt;typename _Tp, typename _Up&gt; __gnu_cxx::__promote_2&lt; _Tp, _Up &gt;::__type pow (_Tp __x, _Up __y)
template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; pow (const _Tp &amp;__x, const std::complex&lt; _Tp &gt; &amp;__y)
template&lt;typename _Tp, typename _Up&gt; std::complex&lt; typename __gnu_cxx::__promote_2&lt; _Tp, _Up &gt;::__type &gt; pow (const _Tp &amp;__x, const std::complex&lt; _Up &gt; &amp;__y)
template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; pow (const std::complex&lt; _Tp &gt; &amp;__x, const _Tp &amp;__y)
template&lt;typename _Tp, typename _Up&gt; std::complex&lt; typename __gnu_cxx::__promote_2&lt; _Tp, _Up &gt;::__type &gt; pow (const std::complex&lt; _Tp &gt; &amp;__x, const _Up &amp;__y)
Additional overloads [8.1.9]. template&lt;typename _Tp&gt; std::complex&lt; _Tp &gt; pow (const std::complex&lt; _Tp &gt; &amp;__x, const std::complex&lt; _Tp &gt; &amp;__y)
template&lt;typename _Tp, typename _Up&gt; std::complex&lt; typename __gnu_cxx::__promote_2&lt; _Tp, _Up &gt;::__type &gt; pow (const std::complex&lt; _Tp &gt; &amp;__x, const std::complex&lt; _Up &gt; &amp;__y)
float pow (float __x, float __y)
long double pow (long double __x, long double __y)
template&lt;typename _Tp&gt; constexpr _Tp real (const complex&lt; _Tp &gt; &amp;__z)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type riemann_zeta (_Tp __x)
5.2.1.20 Riemann zeta function. float riemann_zetaf (float __x)
long double riemann_zetal (long double __x)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type sph_bessel (unsigned int __n, _Tp __x)
5.2.1.21 Spherical Bessel functions. float sph_besself (unsigned int __n, float __x)
long double sph_bessell (unsigned int __n, long double __x)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type sph_legendre (unsigned int __l, unsigned int __m, _Tp __theta)
5.2.1.22 Spherical associated Legendre functions. float sph_legendref (unsigned int __l, unsigned int __m, float __theta)
long double sph_legendrel (unsigned int __l, unsigned int __m, long double __theta)
template&lt;typename _Tp&gt; __gnu_cxx::__promote&lt; _Tp &gt;::__type sph_neumann (unsigned int __n, _Tp __x)
5.2.1.23 Spherical Neumann functions. float sph_neumannf (unsigned int __n, float __x)
long double sph_neumannl (unsigned int __n, long double __x)</code></pre><h2>Detailed Description</h2>
<p>ISO C++ TR1 entities toplevel namespace is std::tr1.</p> <h2>Function Documentation</h2> <h3>template&lt;typename _Tp&gt; <b>std::complex</b>&lt; _Tp &gt; <b>std::acos</b> (const <b>std::complex</b>&lt; _Tp &gt; &amp; __z) [inline]</h3>
<p>acos(__z) [8.1.2].</p> <h3>template&lt;typename _Tp&gt; <b>std::complex</b>&lt; _Tp &gt; <b>std::acosh</b> (const <b>std::complex</b>&lt; _Tp &gt; &amp; __z) [inline]</h3>
<p>acosh(__z) [8.1.5].</p> <h3>template&lt;typename _Tp&gt; _Tp <b>std::arg</b> (const <b>complex</b>&lt; _Tp &gt; &amp; __z) [inline]</h3>
<p>Return phase angle of <i>z</i>.</p> <h3>template&lt;typename _Tp&gt; <b>std::complex</b>&lt; _Tp &gt; <b>std::asin</b> (const <b>std::complex</b>&lt; _Tp &gt; &amp; __z) [inline]</h3>
<p>asin(__z) [8.1.3].</p> <h3>template&lt;typename _Tp&gt; <b>std::complex</b>&lt; _Tp &gt; <b>std::asinh</b> (const <b>std::complex</b>&lt; _Tp &gt; &amp; __z) [inline]</h3>
<p>asinh(__z) [8.1.6].</p> <h3>template&lt;typename _Tp&gt; <b>std::complex</b>&lt; _Tp &gt; <b>std::atan</b> (const <b>std::complex</b>&lt; _Tp &gt; &amp; __z) [inline]</h3>
<p>atan(__z) [8.1.4].</p> <h3>template&lt;typename _Tp&gt; <b>std::complex</b>&lt; _Tp &gt; <b>std::atanh</b> (const <b>std::complex</b>&lt; _Tp &gt; &amp; __z) [inline]</h3>
<p>atanh(__z) [8.1.7].</p> <h3>template&lt;typename _Tp&gt; _Tp constexpr <b>std::norm</b> (const <b>complex</b>&lt; _Tp &gt; &amp; ) [constexpr]</h3>
<p>Return <i>z</i> magnitude squared.</p> <h3>template&lt;typename _Tp&gt; <b>complex</b>&lt; _Tp &gt; <b>std::polar</b> (const _Tp &amp; __rho, const _Tp &amp; __theta = 0) [inline]</h3>
<p>Return complex with magnitude <i>rho</i> and angle <i>theta</i>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
