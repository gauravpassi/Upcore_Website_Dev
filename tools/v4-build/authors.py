"""Bylines for library articles (2026-10-28). Content JSON names people by slug in "author" and "reviewer";
an empty value means the article is credited to Upcore (the Organization). Only people who have agreed to be
named may be listed here (decided 2026-10-28: Saswata Sengupta; the leadership on /about is not named on
articles). A byline reads "By <name>, Upcore Technologies" and links to the person's section on /about
(/about#<slug>, built by build_about.py from this file); the Article JSON-LD carries a Person node with the
same @id on every article, and /about carries the same node.
2026-12-04: role and profiles filled in from saswatasg.com (LinkedIn could not be read); sameAs is a list.
Bios here are facts only: no certifications or titles the person has not confirmed."""
import chrome as C

PEOPLE = {
    'saswata-sengupta': {
        'name': 'Saswata Sengupta',
        'role': 'Product Manager, Enterprise AI',
        'sameAs': ['https://www.linkedin.com/in/saswatasg', 'https://saswatasg.com'],
        # Shown on /about. No pronouns (decided 2026-12-04): use the name or rephrase.
        'place': 'Kolkata, India',
        'bio': ('Saswata works on product discovery, solution design and delivery for Upcore&rsquo;s client engagements, '
                'starting from the workflow rather than the promise of AI. Before joining Upcore in 2026, Saswata held '
                'product roles in B2B SaaS and D2C commerce. Saswata holds an MBA in Marketing and Analytics from IIT '
                'Jodhpur and a B.Tech in Mechanical Engineering, and has completed Anthropic Academy courses including '
                'Claude Code in Action, Introduction to Model Context Protocol and Introduction to Agent Skills.'),
    },
}
AFFILIATION = 'Upcore Technologies'


def person_id(slug):
    return C.SITE + '/#person-' + slug


def about_url(slug, absolute=False):
    """The person's section on /about (anchor = slug); bylines and the Person node's url point here."""
    return (C.SITE + C.FINAL_URL['about'] if absolute else C.URL['about']) + '#' + slug


def same_as(slug):
    s = PEOPLE[slug].get('sameAs') or []
    return [s] if isinstance(s, str) else list(s)


def person(slug):
    """Article JSON-LD Person node; a KeyError here means the JSON names someone not in PEOPLE."""
    p = PEOPLE[slug]
    node = {'@type': 'Person', '@id': person_id(slug), 'name': p['name'], 'url': about_url(slug, absolute=True), 'worksFor': {'@id': C.ORG_ID}}
    if p.get('role'):
        node['jobTitle'] = p['role']
    if same_as(slug):
        node['sameAs'] = same_as(slug)
    return node


def link(slug):
    return f'<a href="{about_url(slug)}">{PEOPLE[slug]["name"]}</a>, {AFFILIATION}'
