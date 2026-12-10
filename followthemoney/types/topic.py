from typing import ClassVar

from babel.core import Locale

from followthemoney.types.common import EnumType, EnumValues, PropertyTypeToDict
from followthemoney.util import defer as _
from followthemoney.util import gettext


class TopicType(EnumType):
    """Topics define a controlled vocabulary of terms applicable to some
    entities, such as companies and people. They describe categories of
    journalistic interest which may apply to the given entity, for example
    if a given person is a criminal or a politician.

    Besides the informative value, topics are ultimately supposed to bear
    fruits in the context of graph-based data analysis, where they would
    enable queries such as _find all paths between a government procurement
    award and a politician_."""

    name = "topic"
    group = "topics"
    label = _("Topic")
    plural = _("Topics")
    matchable = False
    max_length = 64

    _TOPICS: ClassVar[dict[str, str]] = {
        "crime": _("Crime"),
        "crime.fraud": _("Fraud"),
        "crime.cyber": _("Cybercrime"),
        "crime.fin": _("Financial crime"),
        "crime.env": _("Environmental violations"),
        "crime.theft": _("Theft"),
        "crime.war": _("War crimes"),
        "crime.boss": _("Criminal leadership"),
        "crime.terror": _("Terrorism"),
        "crime.traffick": _("Trafficking"),
        "crime.traffick.drug": _("Drug trafficking"),
        "crime.traffick.human": _("Human trafficking"),
        "forced.labor": _("Forced labor"),
        "asset.frozen": _("Frozen asset"),
        "wanted": _("Wanted"),
        "corp.offshore": _("Offshore"),
        "corp.shell": _("Shell company"),
        "corp.public": _("Public listed company"),
        "corp.disqual": _("Disqualified"),
        "corp.clone": _("Clone of real entity"),
        "gov": _("Government"),
        "gov.national": _("National government"),
        "gov.state": _("State government"),
        "gov.muni": _("Municipal government"),
        "gov.soe": _("State-owned enterprise"),
        "gov.igo": _("Intergovernmental organization"),
        "gov.head": _("Head of government or state"),
        "gov.admin": _("Civil service"),
        "gov.executive": _("Executive branch of government"),
        "gov.legislative": _("Legislative branch of government"),
        "gov.judicial": _("Judicial branch of government"),
        "gov.security": _("Security services"),
        "gov.financial": _("Central banking and financial integrity"),
        "gov.religion": _("Religious leadership"),
        "fin": _("Financial services"),
        "fin.bank": _("Bank"),
        "fin.fund": _("Fund"),
        "fin.adivsor": _("Financial advisor"),
        "mare.detained": _("Maritime detention"),
        "mare.shadow": _("Shadow fleet"),
        "mare.sts": _("Ship-to-ship transfer"),
        "reg.action": _("Regulator action"),
        "reg.warn": _("Regulator warning"),
        "role.pep": _("PEP"),
        "role.pep.frmr": _("Former PEP"),
        "role.pep.intl": _("International PEP"),
        "role.pep.natl": _("National PEP"),
        "role.pol": _("Politician"),
        "role.rca": _("Close Associate"),
        "role.judge": _("Judge"),
        "role.civil": _("Civil servant"),
        "role.diplo": _("Diplomat"),
        "role.lawyer": _("Lawyer"),
        "role.acct": _("Accountant"),
        "role.spy": _("Spy"),
        "role.oligarch": _("Oligarch"),
        "role.journo": _("Journalist"),
        "role.act": _("Activist"),
        "role.lobby": _("Lobbyist"),
        "pol.party": _("Political party"),
        "pol.union": _("Union"),
        "rel": _("Religion"),
        "mil": _("Military"),
        "sanction": _("Sanctioned"),
        "sanction.linked": _("Sanction-linked"),
        "sanction.control": _("Sanction ownership or control"),
        "sanction.counter": _("Counter-sanctioned"),
        "export.control": _("Export controlled"),
        "export.control.linked": _("Export control-linked"),
        # For BIS 50% rule:
        "export.control.control": _("Export control affiliate"),
        "export.risk": _("Trade risk"),
        "invest.risk": _("Investment risk"),
        "invest.ban": _("Investment ban"),
        "geo.risk": _("High-risk area"),
        "debarment": _("Debarred"),
        "poi": _("Person of interest"),
    }

    RISKS: ClassVar[set[str]] = {
        "corp.clone",
        "corp.disqual",
        "crime.boss",
        "crime.fin",
        "crime.fraud",
        "crime.terror",
        "crime.theft",
        "crime.traffick",
        "crime.war",
        "crime",
        "debarment",
        "export.control",
        "export.control.control",
        "export.control.linked",
        "export.risk",
        "geo.risk",
        "invest.risk",
        "invest.ban",
        "poi",
        "mare.detained",
        "mare.shadow",
        "reg.action",
        "reg.warn",
        "role.oligarch",
        "role.pep",
        "role.rca",
        "sanction.control",
        "sanction.counter",
        "sanction.linked",
        "sanction",
        "wanted",
    }
    """A set of topics that imply a counterparty risk in business dealings."""

    def _locale_names(self, locale: Locale) -> EnumValues:
        return {k: gettext(v) for (k, v) in self._TOPICS.items()}

    def to_dict(self) -> PropertyTypeToDict:
        """Include the risk topics, so model consumers can tell them apart
        without a copy of this set."""
        data = super().to_dict()
        data["risks"] = sorted(self.RISKS)
        return data
